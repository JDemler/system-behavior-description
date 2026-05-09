---
name: sbd-reducer
description: Reduces and sharpens a System Behavior Description (SBD). Use when improving SBD structure, removing duplication, resolving conflicts, or making the description smaller and clearer.
---

# SBD Reducer

Read and understand `SBD.md`, then read the relevant files in `sbd/`.

Improve the SBD by making it smaller, clearer, and less contradictory:

1. Identify duplicated intent, behavior, constraints, status, or evidence.
2. Identify conflicting statements.
3. Prefer headings and prose for same-file hierarchy.
4. Prefer frontmatter only for file identity, status, and cross-file relationships.
5. Keep `# Not Implemented` and `# Implementation Diverged` only when they have child headings.
6. Apply the changes directly to the SBD.

Do not add implementation code unless the user explicitly asks for it.
