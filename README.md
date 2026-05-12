# Manifest-Driven Development Agent Pack

This pack contains the Manifest-Driven Development (MDD) guide, reusable agent
skills, and starter templates for maintaining an implementation-aligned
description of a software system.

MDD is intentionally lightweight: simple systems should be readable as plain
Markdown, while complex systems can add status, evidence, and cross-file
relationships where they help.

## Contents

- `MDD.md`: the MDD authoring guide and format reference.
- `skills/`: portable agent skills that know how to reduce, reconcile, debug,
  and extend an MDD.
- `templates/`: starter MDD files for a new system.
- `tools/mdd-status/`: Python CLI for reporting unimplemented MDD behavior.
- `install.sh`: installs or symlinks the skills into Cursor, Claude, or Codex
  skill directories.
- `manifest.json`: package metadata for future tooling.

## Install

Run from the package directory:

```bash
sh install.sh cursor --project /path/to/project
sh install.sh cursor --global
sh install.sh claude --project /path/to/project
sh install.sh claude --global
sh install.sh codex --global
```

By default the installer copies skill directories. Add `--link` to symlink them
instead:

```bash
sh install.sh cursor --project /path/to/project --link
```

## Tool Targets

- Cursor project skills: `.cursor/skills/`
- Cursor global skills: `~/.cursor/skills/`
- Claude project skills: `.claude/skills/`
- Claude global skills: `~/.claude/skills/`
- Codex global skills: `~/.codex/skills/`

## Start A New MDD

Copy `MDD.md` into the target repository and create an `mdd/` directory from the
template:

```bash
mkdir -p mdd
cp -R templates/mdd/example-system mdd/my-system
```

Then replace the template text with the intended system behavior.

## Status Tool

Run the Python status tool directly:

```bash
python tools/mdd-status/mdd-status --dir mdd
```

Or install it as a command:

```bash
python -m pip install tools/mdd-status
mdd-status --dir mdd
```
