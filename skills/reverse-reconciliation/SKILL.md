---
name: reverse-reconciliation
description: Captures implemented behavior that is missing from a System Behavior Description (SBD). Use when code does something intentional that is not yet described in sbd/.
---

# Reverse Reconciliation

If no input is given, ask which part of the system the user thinks is not mapped
to the SBD.

Process:

1. Read `SBD.md`.
2. Read the relevant implementation.
3. Read the relevant SBD slice, if one exists.
4. Summarize the one-sentence diff between implementation and SBD.
5. Ask the user whether to persist that aspect of the system in the SBD.
6. If approved, add the behavior, constraint, status, and evidence where useful.

Prefer adding implemented behavior into the regular slice hierarchy, not under
`# Not Implemented`.
