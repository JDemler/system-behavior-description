---
name: change-intent-reconciler
description: Reconciles a proposed ChangeIntent against a Manifest-Driven Development (MDD). Use when deciding whether a desired behavior change is already covered, conflicts, or can be integrated into mdd/.
---

# Change Intent Reconciler

A ChangeIntent communicates a desire to change system behavior. It is ephemeral:
do not persist it as a repository artifact. When implemented, capture the change
intent in the commit message body.

Process:

1. Read `MDD.md` to understand the MDD format.
2. Read the relevant files in `mdd/`.
3. Understand the ChangeIntent and ask clarifying questions if it is ambiguous.
4. Classify the outcome as `Already Implemented`, `Conflicting`, or `Integratable`.

## Already Implemented

Output the specific behaviors, scenarios, constraints, and evidence that already
cover the ChangeIntent.

## Conflicting

List the MDD files or sections that conflict with the ChangeIntent and offer a
way to resolve the conflict.

## Integratable

Integrate the ChangeIntent into the MDD. If the behavior is intended but not
implemented yet, add it under `# Not Implemented` in the relevant MDD file.

Do not update a persisted ChangeIntent status. Update MDD status and evidence
only where appropriate.
