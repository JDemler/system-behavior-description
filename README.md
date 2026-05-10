# System Behavior Description Agent Pack

This pack contains the System Behavior Description (SBD) guide, reusable agent
skills, and starter templates for maintaining an implementation-aligned
description of a software system.

SBD is intentionally lightweight: simple systems should be readable as plain
Markdown, while complex systems can add status, evidence, and cross-file
relationships where they help.

## Contents

- `SBD.md`: the SBD authoring guide and format reference.
- `skills/`: portable agent skills that know how to reduce, reconcile, debug,
  and extend an SBD.
- `templates/`: starter SBD files for a new system.
- `tools/sbd-status/`: Python CLI for reporting unimplemented SBD behavior.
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

## Start A New SBD

Copy `SBD.md` into the target repository and create an `sbd/` directory from the
template:

```bash
mkdir -p sbd
cp -R templates/sbd/example-system sbd/my-system
```

Then replace the template text with the intended system behavior.

## Status Tool

Run the Python status tool directly:

```bash
python tools/sbd-status/sbd-status --dir sbd
```

Or install it as a command:

```bash
python -m pip install tools/sbd-status
sbd-status --dir sbd
```
