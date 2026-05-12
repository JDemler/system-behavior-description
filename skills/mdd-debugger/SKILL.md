---
name: mdd-debugger
description: Uses bug reports to determine whether the Manifest-Driven Development (MDD) is missing behavior, conflicts with itself, or has implementation divergence. Use when debugging via MDD first.
---

# MDD Debugger

Take the bug report, or ask for one if none was provided.

Process:

1. Read `MDD.md` and the relevant files in `mdd/`.
2. Decide whether the bug report describes intended behavior that is missing from the MDD, behavior that conflicts with the MDD, or implementation divergence.
3. If the MDD is missing intent, propose or add it under the relevant slice.
4. If the implementation diverged, record it under `# Implementation Diverged`.
5. If the report describes unimplemented intended behavior, place it under `# Not Implemented`.

Do not fix the implementation directly unless the user explicitly asks for code
changes.
