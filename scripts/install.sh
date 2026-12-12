#!/usr/bin/env bash
# Idempotent installer for Sahapap-Usadee/sahapap-skills.
# Syncs owned skills into ~/.agents/skills, links all into ~/.claude/skills,
# and links sahapap-mode + update-agent-skills into ~/.cursor/skills.
set -euo pipefail

if [ -L "$HOME/.local/share/sahapap-skills/current" ] || [ -f "$HOME/.local/share/sahapap-skills/installed.json" ]; then
  echo "Stable installation detected. Use the versioned Quick Install command to update." >&2
  exit 1
fi

MODE="copy"
DRY_RUN=0
WITH_UPSTREAM=0

usage() {
  cat <<'EOF'
Usage: bash scripts/install.sh [--mode copy|symlink] [--with-upstream] [--dry-run]

Options:
  --mode copy       Copy skills/<name> into ~/.agents/skills/<name> (default; safest across harnesses).
  --mode symlink    Symlink ~/.agents/skills/<name> directly to this repo checkout.
  --with-upstream   Bootstrap & sync upstream pstack, core mattpocock/skills (15), and anthropics/skills (claude-api).
  --dry-run         Print intended actions without modifying files.
  -h, --help        Show this help text.
EOF
}

while [ "$#" -gt 0 ]; do
  case "$1" in
    --mode)
      [ "$#" -ge 2 ] || { usage >&2; exit 2; }
      MODE="$2"
      shift 2
      ;;
    --with-upstream)
      WITH_UPSTREAM=1
      shift
      ;;
    --dry-run)
      DRY_RUN=1
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "Unknown option: $1" >&2
      usage >&2
      exit 2
      ;;
  esac
done

case "$MODE" in
  copy|symlink) ;;
  *) echo "Invalid --mode: $MODE (expected copy or symlink)" >&2; exit 2 ;;
esac

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd -- "$SCRIPT_DIR/.." && pwd)"
SRC_DIR="$REPO_ROOT/skills"

AGENTS_DIR="$HOME/.agents/skills"
CLAUDE_DIR="$HOME/.claude/skills"
CURSOR_DIR="$HOME/.cursor/skills"
CURSOR_TOP_SKILLS="sahapap-mode update-agent-skills"

is_in_list() {
  local needle="$1"
  local haystack="$2"
  case " $haystack " in
    *" $needle "*) return 0 ;;
    *) return 1 ;;
  esac
}

run_cmd() {
  if [ "$DRY_RUN" -eq 1 ]; then
    printf '[dry-run]'
    printf ' %q' "$@"
    printf '\n'
  else
    "$@"
  fi
}

[ -d "$SRC_DIR" ] || { echo "ERROR: skills/ directory not found at $SRC_DIR" >&2; exit 1; }

manifest="$SRC_DIR/update-agent-skills/scripts/owned-skills.txt"
if ! (for skill in "$SRC_DIR"/*/SKILL.md; do basename "$(dirname "$skill")"; done) |
    LC_ALL=C sort | diff -u "$manifest" -; then
  echo "ERROR: owned-skills.txt must list the shipped skills." >&2
  exit 1
fi

# Preflight: detect any conflicting real directories before mutating state.
# (ln -sfn into an existing real directory would silently nest a symlink inside it.)
conflicts=0
for src in "$SRC_DIR"/*; do
  [ -f "$src/SKILL.md" ] || continue
  name="$(basename "$src")"
  dest="$AGENTS_DIR/$name"
  claude_target="$CLAUDE_DIR/$name"
  cursor_target="$CURSOR_DIR/$name"

  if [ "$MODE" = "symlink" ] && [ -d "$dest" ] && [ ! -L "$dest" ]; then
    echo "CONFLICT: $dest is a real directory (remove or back up before --mode symlink)" >&2
    conflicts=$((conflicts + 1))
  fi
  if [ -d "$claude_target" ] && [ ! -L "$claude_target" ]; then
    echo "CONFLICT: $claude_target is a real directory (remove or back up before linking)" >&2
    conflicts=$((conflicts + 1))
  fi
  if is_in_list "$name" "$CURSOR_TOP_SKILLS" && [ -d "$cursor_target" ] && [ ! -L "$cursor_target" ]; then
    echo "CONFLICT: $cursor_target is a real directory (remove or back up before linking)" >&2
    conflicts=$((conflicts + 1))
  fi
done

if [ "$conflicts" -gt 0 ]; then
  echo "ERROR: $conflicts conflicting real director(y/ies) found; aborting without modifying files." >&2
  exit 1
fi

run_cmd mkdir -p "$AGENTS_DIR" "$CLAUDE_DIR" "$CURSOR_DIR"

installed=0
for src in "$SRC_DIR"/*; do
  [ -f "$src/SKILL.md" ] || continue
  name="$(basename "$src")"
  dest="$AGENTS_DIR/$name"

  if [ "$MODE" = "copy" ]; then
    if [ -L "$dest" ]; then
      run_cmd rm -f "$dest"
    fi
    run_cmd mkdir -p "$dest"
    run_cmd rsync -a --delete --exclude='.DS_Store' --exclude='*.bak' "$src/" "$dest/"
    if [ "$name" = "update-agent-skills" ]; then
      run_cmd cp "$REPO_ROOT/scripts/check_references.py" "$dest/scripts/"
      run_cmd cp "$REPO_ROOT/upstream.lock.json" "$dest/"
    fi
  else
    run_cmd ln -sfn "$src" "$dest"
  fi

  # Ensure helper scripts remain executable
  if [ "$DRY_RUN" -eq 0 ] && [ -d "$dest/scripts" ]; then
    find "$dest/scripts" -type f \( -name '*.sh' -o -name '*.py' \) -exec chmod +x {} +
  fi

  # Link into Claude Code skills dir
  run_cmd ln -sfn "$dest" "$CLAUDE_DIR/$name"

  # Link top-level orchestrator & updater into Cursor skills dir
  if is_in_list "$name" "$CURSOR_TOP_SKILLS"; then
    run_cmd ln -sfn "$dest" "$CURSOR_DIR/$name"
  fi

  installed=$((installed + 1))
done

echo "Installed $installed owned skills (mode=$MODE, dry_run=$DRY_RUN) into $AGENTS_DIR"

if [ "$WITH_UPSTREAM" -eq 1 ]; then
  echo ""
  run_cmd bash "$AGENTS_DIR/update-agent-skills/scripts/update-skills.sh" --bootstrap
fi

if [ "$DRY_RUN" -eq 1 ]; then
  run_cmd python3 "$AGENTS_DIR/update-agent-skills/scripts/audit-sahapap-mode.py"
  exit 0
fi

if [ -f "$AGENTS_DIR/update-agent-skills/scripts/audit-sahapap-mode.py" ]; then
  echo ""
  python3 "$AGENTS_DIR/update-agent-skills/scripts/audit-sahapap-mode.py" || {
    echo "NOTE: audit-sahapap-mode.py reported issues (on a fresh machine, upstream skills may not be synced yet)."
    echo "Run 'bash scripts/install.sh --with-upstream' (or 'bash ~/.agents/skills/update-agent-skills/scripts/update-skills.sh --bootstrap') on a fresh machine."
    exit 1
  }
fi
