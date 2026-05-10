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
    not_implemented: list[str] = field(default_factory=list)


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

    in_not_implemented = False
    for line in lines[body_start:]:
        if line.startswith("# "):
            heading = line.removeprefix("# ").strip()
            in_not_implemented = heading.casefold() == "not implemented"
            continue
        if in_not_implemented and line.startswith("## "):
            parsed.not_implemented.append(line.removeprefix("## ").strip())

    return parsed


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
        return "Everything in the SBD is marked implemented."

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


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Report unimplemented behavior in an SBD tree."
    )
    parser.add_argument(
        "--dir",
        default="sbd",
        help="root directory to scan for SBD .md files",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        print(render_report(collect_slices(Path(args.dir))))
    except OSError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0
