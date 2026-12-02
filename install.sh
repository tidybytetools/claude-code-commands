#!/bin/sh
# Install the commands into Claude Code (and optionally Cursor).
#   sh install.sh                 copy into ~/.claude/commands (all your projects)
#   sh install.sh --project       copy into ./.claude/commands (this project only)
#   sh install.sh --cursor        also write Cursor versions into ./.cursor/commands
#   sh install.sh --templates     also copy the 5 CLAUDE.md templates to ./claude-md-templates
#   sh install.sh --force         replace same-named files (default: skip them)
#   sh install.sh --dry-run       print what would happen, change nothing
set -e
ROOT=$(CDPATH= cd -- "$(dirname "$0")" && pwd)
FORCE=0; PROJECT=0; CURSOR=0; TEMPLATES=0; DRY=0
for a in "$@"; do
  case "$a" in
    --force) FORCE=1 ;;
    --project) PROJECT=1 ;;
    --cursor) CURSOR=1 ;;
    --templates) TEMPLATES=1 ;;
    --dry-run) DRY=1 ;;
    *) echo "unknown option: $a"; exit 2 ;;
  esac
done
if [ "$PROJECT" -eq 1 ]; then DEST="$(pwd)/.claude/commands"; else DEST="$HOME/.claude/commands"; fi

copy_file() {
  src="$1"; target="$2"
  if [ -e "$target" ] && [ "$FORCE" -ne 1 ]; then
    echo "skip $target (already exists; pass --force to replace)"
  elif [ "$DRY" -eq 1 ]; then
    echo "would install $target"
  else
    cp "$src" "$target"
    echo "installed $target"
  fi
}

[ "$DRY" -eq 1 ] || mkdir -p "$DEST"
for f in "$ROOT"/commands/*.md; do
  copy_file "$f" "$DEST/$(basename "$f")"
done

if [ "$CURSOR" -eq 1 ]; then
  CDEST="$(pwd)/.cursor/commands"
  if [ "$DRY" -eq 1 ]; then
    echo "would write Cursor commands into $CDEST"
  else
    python3 "$ROOT/tools/make_cursor_commands.py" "$ROOT/commands" "$CDEST"
  fi
fi

if [ "$TEMPLATES" -eq 1 ]; then
  TDEST="$(pwd)/claude-md-templates"
  if [ "$DRY" -eq 1 ]; then
    echo "would copy templates into $TDEST"
  else
    mkdir -p "$TDEST"
    for f in "$ROOT"/templates/*.md; do copy_file "$f" "$TDEST/$(basename "$f")"; done
  fi
fi
echo "Done. Start a new Claude Code session and type / to see the commands."
