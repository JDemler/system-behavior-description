---
name: reverse-reconciliation
description: Captures implemented behavior that is missing from a Manifest-Driven Development (MDD). Use when code does something intentional that is not yet described in mdd/.
---

# Reverse Reconciliation

If no input is given, ask which part of the system the user thinks is not mapped
to the MDD.

Process:

1. Read `MDD.md`.
2. Read the relevant implementation.
3. Read the relevant MDD slice, if one exists.
4. Summarize the one-sentence diff between implementation and MDD.
5. Ask the user whether to persist that aspect of the system in the MDD.
6. If approved, add the behavior, constraint, status, and evidence where useful.

Prefer adding implemented behavior into the regular slice hierarchy, not under
`# Not Implemented`.
