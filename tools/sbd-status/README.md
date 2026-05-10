# sbd-status

`sbd-status` scans an SBD tree and prints behavior that is not yet implemented.
With `--size`, it also reports nonblank LOC and byte counts for the SBD and the
implementation files referenced by `status.implementation.files`, including the
implementation-to-SBD ratio for checking a 10x size target.

It reports:

- Slice files whose `status.implementation.status` is present and not
  `implemented`.
- Child headings listed under a `# Not Implemented` section in otherwise
  implemented slice files.
- Optional SBD-to-implementation LOC and byte size metrics.

Run directly from the repository:

```bash
python tools/sbd-status/sbd-status --dir path/to/sbd
python tools/sbd-status/sbd-status --dir path/to/sbd --size
```

Install as a Python command:

```bash
python -m pip install tools/sbd-status
sbd-status --dir path/to/sbd
```
