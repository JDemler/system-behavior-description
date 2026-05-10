---
name: sbd-reconciler
description: Reconciles a System Behavior Description (SBD) against an implementation. Use when comparing sbd/ to source code, fixing implementation drift, or updating SBD status and evidence.
---

# SBD Reconciler

Read `SBD.md`, then read the relevant files in `sbd/` and the implementation.

When during the implementation some ambiguities are resolved, also update the sbd.

Reconcile in this order:

1. Understand the intended behavior or constraint in the SBD.
2. Inspect the implementation that should realize it.
3. Determine whether the implementation is aligned, missing, or diverged.
4. If the user wants implementation changes, update the code so it adheres to the SBD.
5. Update SBD status only where it helps future readers or reconciliation.
6. Add evidence when available, but do not manufacture evidence.

Evidence can be unit tests, e2e tests, API tests, load tests, screenshots,
recordings, traces, logs, issues, manual notes, or monitoring dashboards. A
local path or URL is acceptable.
