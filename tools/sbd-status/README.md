# sbd-status

`sbd-status` scans an SBD tree and prints behavior that is not yet implemented.

It reports:

- Slice files whose `status.implementation.status` is present and not
  `implemented`.
- Child headings listed under a `# Not Implemented` section in otherwise
  implemented slice files.

Run directly from the repository:

```bash
python tools/sbd-status/sbd-status --dir path/to/sbd
```

Install as a Python command:

```bash
python -m pip install tools/sbd-status
sbd-status --dir path/to/sbd
```
