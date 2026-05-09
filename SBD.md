# System Behavior Description (SBD)

> "Simple things should be simple, complex things possible." - Alan Kay

The SBD describes the intended system before it describes the implementation.
Each node should answer one clear question and link to the node it refines,
realizes, or constrains.

## Structure

The repository should stay shallow enough for humans to explore. Folders model
systems and broad product areas, not every refinement in the graph. Within a
file, Markdown headings model the local hierarchy.

```text
sbd/
  <system-intent>/
    intent.md
    <slice>.md
```

For example:

```text
sbd/
  multiplayer-snake-game/
    intent.md
    lobby.md
    gameplay.md
    auth.md
    leaderboard.md
    architecture.md
```

The filesystem answers "what area am I exploring?" The headings inside a file
answer "how does this area decompose?"

- Use `SystemIntent` for why the system exists or what outcome it must preserve.
- Use `Behavior` for observable things the system does to realize an intent.
- Use `TechnicalConstraint` for rules that limit or shape how intents and behaviors may be implemented.

## File Format

Each SBD file is Markdown with YAML frontmatter.

- Put file identity, type, status, and cross-file references in YAML frontmatter.
- Put meaning, hierarchy, rationale, examples, open questions, and acceptance notes in the Markdown body.
- Avoid long prose in YAML.
- Avoid repeating metadata on every same-file heading.

Example:

```md
---
type: sbd-slice
title: Gameplay
realizes: ./intent.md
status:
  implementation:
    status: implemented
    files:
      - src/game.go
  evidence:
    - kind: unit-test
      path: src/game_test.go
      name: TestStepWrapsAroundEdges
    - kind: screenshot
      path: artifacts/wrap-field.png
    - kind: issue
      path: https://github.com/example/repo/issues/123
---

# Gameplay

## Behavior: Each Player Controls Their Own Snake on a Shared Field

During a round, every player controls one snake on the same shared playing field.

### Behavior: Playing Field Wraps at the Edges

When a snake moves past an edge of the playing field, it reappears on the
opposite edge.
```

## Status And Evidence

`status` describes what is known about the relationship between the SBD and the
implementation. It is optional. Do not add status metadata unless it helps a
reader or reconciler understand the current state.

Use `status.implementation.status` for the implementation state, for example
`implemented`, `not-implemented`, or `diverged`. Use
`status.implementation.files` for the source files that contain the relevant
implementation.

`evidence` is optional. Evidence explains what artifacts support the current
status. Implementation files are where the behavior lives; evidence is why we
believe the behavior matches, does not match, or is absent from the
implementation.

Evidence should stay lightweight. In most cases a simple unit-test should
suffice. Evidence can also be absent. It is not possible to have evidence for
everything.

```yaml
status:
  implementation:
    status: implemented
    files:
      - src/game.go
  evidence:
    - kind: unit-test
      path: src/game_test.go
      name: TestStepWrapsAroundEdges
```

Allowed evidence includes, but is not limited to automated tests,
human-observable artifacts, and operational records. Examples:

- `unit-test`
- `e2e-test`
- `api-test`
- `load-test`
- `screenshot`
- `recording`
- `trace`
- `log`
- `issue`
- `manual-note`
- `monitoring-dashboard`

`path` may be a repository path or a URL. `name` is optional and useful when the
path points to a file or suite that contains multiple checks.

## Section Status

Same-file headings inherit the file's status by default. Do not add `status`,
`id`, `realizes`, or `refines` lines to every heading just to restate what the
file structure already says.

Use explicit lifecycle headings only when a section diverges from the file's
default status.

### Not Implemented

Use a `# Not Implemented` heading for intended behavior, intent, or constraints
that belong in the SBD but are not implemented yet. The change-intent-reconciler
may add newly integrated behavior specs under this heading when a change intent
fits the SBD but has not been implemented.

Only include `# Not Implemented` if it has child headings. Do not keep an empty
placeholder.

Example:

```md
# Not Implemented

## Behavior: Players Can Rematch With the Same Group

After a round ends, players may start another game with the same group without
returning through the public lobby.
```

When the behavior is implemented, move it into the regular slice hierarchy and
remove `# Not Implemented` if it no longer has children.

### Implementation Diverged

Use a `# Implementation Diverged` heading for bugs: cases where the current
implementation does not match the SBD's intended behavior. These entries record
observed divergence, not new product intent.

Only include `# Implementation Diverged` if it has child headings. Do not keep an
empty placeholder.

Example:

```md
# Implementation Diverged

## Bug: Countdown Aborts When a Player Disconnects

The intended behavior says countdown continues after disconnect, but the current
implementation aborts the countdown when a counted player leaves.
```

When the bug is fixed, remove the divergence entry. The intended behavior should
remain in the regular slice hierarchy.

## Relationships

Use headings for same-file hierarchy. Use typed references in frontmatter or
brief prose when a relationship crosses files or is otherwise non-obvious.

- `realizes`: references the `SystemIntent` a slice or behavior supports.
- `appliesTo`: references the `SystemIntent`, slice, or behavior constrained by a `TechnicalConstraint`.
- `dependsOn`: references a node or section that must hold before this node can hold.
- `conflictsWith`: references a node or section that may be incompatible with this node.

Prefer semantic relationship names over generic `parent` or `children` fields.

## Change Intent

Change intent is ephemeral. It describes why a change is being made while the
change is being designed, reviewed, or reconciled, but it is not part of the SBD
repository structure.

When a change is implemented, its intent should be captured in the commit
message. The repository should contain the resulting SBD state, not a persisted
history of proposed changes.

## File Types

### SystemIntent

Frontmatter:

```yaml
type: system-intent
title: required
users: optional
status: optional
```

Body:

- Describe the purpose, outcome, or invariant the system should satisfy.
- Link to the slice files that decompose the system.

### SBD Slice

Frontmatter:

```yaml
type: sbd-slice
title: required
realizes: ../intent.md
status: optional
```

Body:

- Use headings like `## Behavior: ...` and `## Technical Constraint: ...`.
- Use nested headings for local decomposition.
- Add `# Not Implemented` or `# Implementation Diverged` only when needed.
