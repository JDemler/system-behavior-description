---
type: mdd-slice
title: Status Reporting
realizes: ./intent.md
status:
  implementation:
    status: implemented
    files:
      - ../src/mdd_status/cli.py
      - ../src/mdd_status/__main__.py
      - ../mdd-status
  evidence:
    - kind: unit-test
      path: ../tests/test_cli.py
      name: StatusReportTest
---

# Status Reporting

## Behavior: The Command Scans An MDD Tree

When invoked, the command scans the directory provided with `--dir`.

If `--dir` is omitted, the command scans `mdd`.

The scan includes Markdown files below the target directory, sorted by path.

If the target path is a Markdown file, the command scans that file. If the target
path is a non-Markdown file, the command ignores it.

## Behavior: Slice Frontmatter Determines Implementation Status

For each scanned Markdown file, the command reads YAML-style frontmatter only
when the file begins with a `---` line.

The command extracts `title` from frontmatter when present.

The command extracts implementation state from
`status.implementation.status`.

Files without frontmatter or without implementation status do not count as
unimplemented slices.

## Behavior: Non-Implemented Slice Statuses Are Reported

When a scanned file has `status.implementation.status` set to any value other
than `implemented`, the command reports that file under `Slices not implemented`.

Each reported slice includes its title when present, its implementation status,
and its path.

If the file has no title, the command uses the file name as the label.

## Behavior: Not Implemented Sections Are Reported Inside Implemented Slices

When a scanned file is marked `implemented`, the command looks for a top-level
`# Not Implemented` section.

Second-level headings inside that section are reported as not implemented
behavior within the otherwise implemented slice.

Headings below the second level are not reported as separate behavior items.

## Behavior: Fully Implemented Trees Produce A Success Message

When no scanned file has a non-implemented status and no implemented slice
contains reported not-implemented behavior, the command prints:

```text
Everything in the MDD is marked implemented.
```

## Behavior: Size Metrics Compare MDD To Implementation

When invoked with `--size`, the command reports nonblank LOC and byte counts for
the scanned MDD Markdown files and for implementation files referenced by
`status.implementation.files`.

Implementation file paths are resolved relative to the MDD file that references
them.

Each implementation file is counted at most once, even when multiple MDD files
reference it.

The size report includes implementation-to-MDD ratios for LOC and bytes.

The report states whether each ratio meets the 10x target.

Referenced implementation files that cannot be read are listed as missing and do
not contribute to implementation totals.

## Behavior: Filesystem Errors Produce A Non-Zero Exit

When scanning fails because the target path cannot be read, the command prints an
error message to standard error and exits with status `1`.

Successful reports exit with status `0`.

## Technical Constraint: The Tool Has No Runtime Third-Party Dependencies

The command uses only the Python standard library at runtime so it can be run
directly from the repository or installed as a small Python package.
