---
type: system-intent
title: sbd-status CLI
status:
  implementation:
    status: implemented
    files:
      - ../src/sbd_status/cli.py
      - ../sbd-status
      - ../pyproject.toml
  evidence:
    - kind: unit-test
      path: ../tests/test_cli.py
---

# sbd-status CLI

The `sbd-status` command gives SBD maintainers a quick, dependency-light way to
see which intended behavior is not yet implemented and whether the SBD remains
substantially smaller than the implementation it describes.

It scans Markdown files in an SBD tree, reads their implementation status from
frontmatter, detects `# Not Implemented` sections, and prints a concise terminal
report. On request, it also compares SBD size to the referenced implementation
files so maintainers can evaluate the 10x less-complexity target.

## Slices

- `status-reporting.md`: command-line scanning, parsing, and report output.
