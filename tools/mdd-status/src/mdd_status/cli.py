from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Iterable, Sequence


TITLE_RE = re.compile(r"^title:\s*(.+?)\s*$", re.MULTILINE)
IMPL_STATUS_RE = re.compile(r"^\s+status:\s*(\S+)\s*$", re.MULTILINE)


@dataclass
class Slice:
    path: Path
    title: str = ""
    implementation_status: str = ""
    implementation_files: list[Path] = field(default_factory=list)
    not_implemented: list[str] = field(default_factory=list)


@dataclass(frozen=True)
class FileSize:
    loc: int = 0
    byte_count: int = 0
    file_count: int = 0


@dataclass(frozen=True)
class SizeReport:
    mdd: FileSize
    implementation: FileSize
    missing_implementation_files: tuple[Path, ...] = ()


def parse_slice(path: Path) -> Slice:
    parsed = Slice(path=path)
    lines = path.read_text(encoding="utf-8").splitlines()

    if not lines or lines[0].strip() != "---":
        return parsed

    frontmatter_lines: list[str] = []
    body_start = len(lines)
    for index, line in enumerate(lines[1:], start=1):
        if line.strip() == "---":
            body_start = index + 1
            break
        frontmatter_lines.append(line)

    frontmatter = "\n".join(frontmatter_lines)
    if title_match := TITLE_RE.search(frontmatter):
        parsed.title = title_match.group(1).strip("\"'")

    implementation_index = frontmatter.find("implementation:")
    if implementation_index >= 0:
        if status_match := IMPL_STATUS_RE.search(frontmatter[implementation_index:]):
            parsed.implementation_status = status_match.group(1).strip("\"'")
        parsed.implementation_files = parse_implementation_files(
            frontmatter[implementation_index:], path.parent
        )

    in_not_implemented = False
    for line in lines[body_start:]:
        if line.startswith("# "):
            heading = line.removeprefix("# ").strip()
            in_not_implemented = heading.casefold() == "not implemented"
            continue
        if in_not_implemented and line.startswith("## "):
            parsed.not_implemented.append(line.removeprefix("## ").strip())

    return parsed


def parse_implementation_files(frontmatter: str, base_dir: Path) -> list[Path]:
    files: list[Path] = []
    in_files = False
    files_indent = 0

    for line in frontmatter.splitlines():
        stripped = line.strip()
        if not stripped:
            continue

        indent = len(line) - len(line.lstrip())
        if in_files and indent <= files_indent and not stripped.startswith("-"):
            break

        if not in_files:
            if re.match(r"^\s+files:\s*$", line):
                in_files = True
                files_indent = indent
            continue

        if file_match := re.match(r"^\s+-\s+(.+?)\s*$", line):
            files.append(base_dir / file_match.group(1).strip("\"'"))

    return files


def markdown_files(root: Path) -> Iterable[Path]:
    if not root.exists():
        raise FileNotFoundError(f"{root}: no such file or directory")
    if root.is_file():
        if root.suffix == ".md":
            yield root
        return
    yield from sorted(path for path in root.rglob("*.md") if path.is_file())


def collect_slices(root: Path) -> list[Slice]:
    return [parse_slice(path) for path in markdown_files(root)]


def render_report(slices: Sequence[Slice]) -> str:
    not_implemented = [
        item
        for item in slices
        if item.implementation_status and item.implementation_status != "implemented"
    ]
    partial = [
        item
        for item in slices
        if item.implementation_status == "implemented" and item.not_implemented
    ]

    if not not_implemented and not partial:
        return "Everything in the MDD is marked implemented."

    output: list[str] = []
    if not_implemented:
        output.append("Slices not implemented:")
        for item in not_implemented:
            label = item.title or item.path.name
            output.append(f"  - {label} [{item.implementation_status}] ({item.path})")

    if partial:
        if output:
            output.append("")
        output.append("Behaviors marked not implemented inside implemented slices:")
        for item in partial:
            output.append(f"  {item.title} ({item.path}):")
            for heading in item.not_implemented:
                output.append(f"    - {heading}")

    return "\n".join(output)


def collect_size_report(slices: Sequence[Slice]) -> SizeReport:
    mdd_size = measure_files(unique_paths(item.path for item in slices))
    implementation_paths = unique_paths(
        path for item in slices for path in item.implementation_files
    )

    existing_paths = [path for path in implementation_paths if path.is_file()]
    missing_paths = tuple(path for path in implementation_paths if not path.is_file())

    return SizeReport(
        mdd=mdd_size,
        implementation=measure_files(existing_paths),
        missing_implementation_files=missing_paths,
    )


def unique_paths(paths: Iterable[Path]) -> list[Path]:
    seen: set[Path] = set()
    unique: list[Path] = []
    for path in paths:
        key = path.resolve()
        if key in seen:
            continue
        seen.add(key)
        unique.append(path)
    return unique


def measure_files(paths: Iterable[Path]) -> FileSize:
    loc = 0
    byte_count = 0
    file_count = 0

    for path in paths:
        content = path.read_bytes()
        byte_count += len(content)
        loc += sum(1 for line in content.decode("utf-8").splitlines() if line.strip())
        file_count += 1

    return FileSize(loc=loc, byte_count=byte_count, file_count=file_count)


def render_size_report(report: SizeReport) -> str:
    output = [
        "Size metrics:",
        f"  MDD: {report.mdd.loc} LOC, {report.mdd.byte_count} bytes across "
        f"{format_file_count(report.mdd.file_count)}",
        "  Implementation: "
        f"{report.implementation.loc} LOC, {report.implementation.byte_count} bytes "
        f"across {format_file_count(report.implementation.file_count)}",
        "  Ratio: "
        f"{format_ratio(report.implementation.loc, report.mdd.loc)} LOC, "
        f"{format_ratio(report.implementation.byte_count, report.mdd.byte_count)} bytes "
        "(implementation / MDD)",
        "  10x target: "
        f"{format_target(report.implementation.loc, report.mdd.loc)} by LOC, "
        f"{format_target(report.implementation.byte_count, report.mdd.byte_count)} "
        "by bytes",
    ]

    if report.missing_implementation_files:
        output.append("  Missing implementation files:")
        for path in report.missing_implementation_files:
            output.append(f"    - {path}")

    return "\n".join(output)


def format_file_count(count: int) -> str:
    if count == 1:
        return "1 file"
    return f"{count} files"


def format_ratio(numerator: int, denominator: int) -> str:
    if denominator == 0:
        return "n/a"
    return f"{numerator / denominator:.1f}x"


def format_target(numerator: int, denominator: int) -> str:
    if denominator == 0:
        return "n/a"
    if numerator / denominator >= 10:
        return "met"
    return "not met"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Report unimplemented behavior in an MDD tree."
    )
    parser.add_argument(
        "--dir",
        default="mdd",
        help="root directory to scan for MDD .md files",
    )
    parser.add_argument(
        "--size",
        action="store_true",
        help="include MDD and implementation LOC/byte size metrics",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        slices = collect_slices(Path(args.dir))
        output = render_report(slices)
        if args.size:
            output = f"{output}\n\n{render_size_report(collect_size_report(slices))}"
        print(output)
    except OSError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0
