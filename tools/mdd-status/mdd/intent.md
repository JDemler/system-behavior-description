---
type: system-intent
title: mdd-status CLI
status:
  implementation:
    status: implemented
    files:
      - ../src/mdd_status/cli.py
      - ../mdd-status
      - ../pyproject.toml
  evidence:
    - kind: unit-test
      path: ../tests/test_cli.py
---

# mdd-status CLI

The `mdd-status` command gives MDD maintainers a quick, dependency-light way to
see which intended behavior is not yet implemented and whether the MDD remains
substantially smaller than the implementation it describes.

It scans Markdown files in an MDD tree, reads their implementation status from
frontmatter, detects `# Not Implemented` sections, and prints a concise terminal
report. On request, it also compares MDD size to the referenced implementation
files so maintainers can evaluate the 10x less-complexity target.

## Slices

- `status-reporting.md`: command-line scanning, parsing, and report output.
