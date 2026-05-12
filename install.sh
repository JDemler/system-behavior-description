#!/usr/bin/env sh
set -eu

usage() {
  cat <<'EOF'
Usage:
  sh install.sh cursor --project /path/to/project [--link]
  sh install.sh cursor --global [--link]
  sh install.sh claude --project /path/to/project [--link]
  sh install.sh claude --global [--link]
  sh install.sh codex --global [--link]

Installs MDD skills into the selected agent skill directory.
EOF
}

tool="${1:-}"
scope="${2:-}"
target="${3:-}"
mode="copy"

if [ "$#" -lt 2 ]; then
  usage
  exit 2
fi

if [ "${4:-}" = "--link" ] || [ "${3:-}" = "--link" ]; then
  mode="link"
fi

pack_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
skills_dir="$pack_dir/skills"

case "$tool:$scope" in
  cursor:--project)
    if [ -z "$target" ] || [ "$target" = "--link" ]; then
      echo "Missing project path." >&2
      usage
      exit 2
    fi
    dest="$target/.cursor/skills"
    ;;
  cursor:--global)
    dest="$HOME/.cursor/skills"
    ;;
  claude:--project)
    if [ -z "$target" ] || [ "$target" = "--link" ]; then
      echo "Missing project path." >&2
      usage
      exit 2
    fi
    dest="$target/.claude/skills"
    ;;
  claude:--global)
    dest="$HOME/.claude/skills"
    ;;
  codex:--global)
    dest="$HOME/.codex/skills"
    ;;
  *)
    usage
    exit 2
    ;;
esac

mkdir -p "$dest"

for skill in "$skills_dir"/*; do
  [ -d "$skill" ] || continue
  name=$(basename "$skill")
  out="$dest/$name"
  rm -rf "$out"
  if [ "$mode" = "link" ]; then
    ln -s "$skill" "$out"
  else
    mkdir -p "$out"
    cp -R "$skill"/. "$out"/
  fi
done

echo "Installed MDD skills to $dest ($mode)."
