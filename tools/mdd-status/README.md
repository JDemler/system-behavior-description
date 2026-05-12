# mdd-status

`mdd-status` scans an MDD tree and prints behavior that is not yet implemented.
With `--size`, it also reports nonblank LOC and byte counts for the MDD and the
implementation files referenced by `status.implementation.files`, including the
implementation-to-MDD ratio for checking a 10x size target.

It reports:

- Slice files whose `status.implementation.status` is present and not
  `implemented`.
- Child headings listed under a `# Not Implemented` section in otherwise
  implemented slice files.
- Optional MDD-to-implementation LOC and byte size metrics.

Run directly from the repository:

```bash
python tools/mdd-status/mdd-status --dir path/to/mdd
python tools/mdd-status/mdd-status --dir path/to/mdd --size
```

Install as a Python command:

```bash
python -m pip install tools/mdd-status
mdd-status --dir path/to/mdd
```
