#!/usr/bin/env bash
set -euo pipefail

if [ -L "$HOME/.local/share/sahapap-skills/current" ] || [ -f "$HOME/.local/share/sahapap-skills/installed.json" ]; then
  echo "Stable installation detected. Use the versioned Quick Install command to update." >&2
  exit 1
fi

CHECK_ONLY=0
BOOTSTRAP=0
for arg in "$@"; do
  case "$arg" in
    --check) CHECK_ONLY=1 ;;
    --bootstrap) BOOTSTRAP=1 ;;
    -h|--help)
      cat <<'EOF'
Usage: bash update-skills.sh [--check | --bootstrap]

Options:
  --check      Check installed skills and pinned upstream revisions without applying updates.
  --bootstrap  Fresh-machine setup: sparse-clone cursor/plugins (pstack) if missing,
               install missing core mattpocock/skills (15) and anthropics/skills (claude-api),
               then sync symlinks and apply disable-model-invocation: true on off-domain skills.
EOF
      exit 0
      ;;
    *)
      echo "Unknown option: $arg (expected --check or --bootstrap)" >&2
      exit 2
      ;;
  esac
done

if [ "$CHECK_ONLY" -eq 1 ] && [ "$BOOTSTRAP" -eq 1 ]; then
  echo "Choose either --check or --bootstrap." >&2
  exit 2
fi

PSTACK_REPO="$HOME/.local/share/cursor-plugins"
AGENTS_DIR="$HOME/.agents/skills"
CLAUDE_DIR="$HOME/.claude/skills"
CLAUDE_AGENTS_DIR="$HOME/.claude/agents"

# Harness-agnostic owned overrides under ~/.agents/skills/ (warn if upstream changes them; swarm maps to parallel-swarm)
OWNED_OVERRIDES="comment-sicko no-comments how arena interrogate recall no-prose reflect figure-it-out show-me-your-work swarm"
# Core Matt Pocock skills referenced by sahapap-mode & playbooks (15)
REQUIRED_MATT_SKILLS="code-review codebase-design diagnosing-bugs domain-modeling grilling handoff improve-codebase-architecture pr prototype research retro tdd to-tickets wizard writing-for-agents"
# Required Anthropic skills (used by skill-audit & learn-and-harden.md for prompt-audit.md)
REQUIRED_ANTHROPIC_SKILLS="claude-api"
# Reserve these names before linking pstack on a fresh host (both sources ship tdd).
SKIP_PSTACK_SKILLS="swarm poteto-mode poteto-help setup-pstack $REQUIRED_MATT_SKILLS $REQUIRED_ANTHROPIC_SKILLS"
# Off-domain / on-demand skills kept installed but hidden from always-on idle context
# Keep legacy setup-pre-commit copies disabled, but never request the retired skill upstream.
OFF_DOMAIN_DMI="git-guardrails-claude-code migrate-to-shoehorn scaffold-exercises setup-pre-commit claude-api resolving-merge-conflicts"

is_in_list() {
  local needle="$1"
  local haystack="$2"
  case " $haystack " in
    *" $needle "*) return 0 ;;
    *) return 1 ;;
  esac
}

echo "=== 1. pstack (cursor/plugins) ==="
if [ ! -d "$PSTACK_REPO/.git" ]; then
  if [ "$BOOTSTRAP" -eq 1 ] && [ "$CHECK_ONLY" -eq 0 ]; then
    echo "Bootstrapping cursor/plugins sparse checkout at $PSTACK_REPO..."
    mkdir -p "$(dirname "$PSTACK_REPO")"
    git clone --filter=blob:none --no-checkout https://github.com/cursor/plugins.git "$PSTACK_REPO"
    git -C "$PSTACK_REPO" sparse-checkout init --cone
    git -C "$PSTACK_REPO" sparse-checkout set pstack harness/pstack
    git -C "$PSTACK_REPO" checkout main
  else
    echo "ERROR: $PSTACK_REPO not found." >&2
    echo "Run: bash ~/.agents/skills/update-agent-skills/scripts/update-skills.sh --bootstrap" >&2
    exit 1
  fi
fi

BEFORE_SHA="$(git -C "$PSTACK_REPO" rev-parse --short HEAD)"
BEFORE_VER="$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1])).get("version","?"))' "$PSTACK_REPO/pstack/.cursor-plugin/plugin.json")"
git -C "$PSTACK_REPO" fetch origin main --quiet
REMOTE_SHA="$(git -C "$PSTACK_REPO" rev-parse --short origin/main)"

if [ "$BEFORE_SHA" = "$REMOTE_SHA" ]; then
  echo "pstack already up to date: v$BEFORE_VER ($BEFORE_SHA)"
else
  echo "pstack updates available: $BEFORE_SHA (v$BEFORE_VER) -> $REMOTE_SHA"
  git -C "$PSTACK_REPO" log --oneline "$BEFORE_SHA..origin/main" -- pstack/ harness/pstack/

  # Alert if upstream modified any of our owned overrides
  changed_paths="$(git -C "$PSTACK_REPO" diff --name-only "$BEFORE_SHA..origin/main" -- pstack/skills/ pstack/agents/ || true)"
  touched_overrides=""
  for ov in $OWNED_OVERRIDES; do
    if echo "$changed_paths" | grep -qE "^pstack/(skills/$ov/|agents/$ov\.md$)"; then
      touched_overrides="$touched_overrides $ov"
    fi
  done
  if [ -n "$touched_overrides" ]; then
    echo "NOTICE — Upstream changed owned overrides (inspect diff to cherry-pick):$touched_overrides"
  fi

  if [ "$CHECK_ONLY" -eq 0 ]; then
    git -C "$PSTACK_REPO" pull --ff-only origin main --quiet
    AFTER_VER="$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1])).get("version","?"))' "$PSTACK_REPO/pstack/.cursor-plugin/plugin.json")"
    echo "Updated pstack to v$AFTER_VER ($REMOTE_SHA)"
  fi
fi

if [ "$CHECK_ONLY" -eq 0 ]; then
  mkdir -p "$AGENTS_DIR" "$CLAUDE_DIR" "$CLAUDE_AGENTS_DIR"

  # Prune dead symlinks pointing into cursor-plugins
  pruned=0
  for dir in "$AGENTS_DIR" "$CLAUDE_DIR" "$CLAUDE_AGENTS_DIR"; do
    for link in "$dir"/*; do
      [ -L "$link" ] || continue
      dest="$(readlink "$link")"
      case "$dest" in
        *"cursor-plugins"*)
          if [ ! -e "$link" ]; then
            rm -f "$link"
            pruned=$((pruned+1))
          fi
          ;;
      esac
    done
  done

  # Re-link pstack skills into ~/.agents/skills (skip blocklisted & owned/Matt dirs)
  linked_a=0
  skipped_a=""
  blocked_a=""
  for d in "$PSTACK_REPO/pstack/skills/"*; do
    [ -d "$d" ] || continue
    name="$(basename "$d")"
    if is_in_list "$name" "$SKIP_PSTACK_SKILLS"; then
      blocked_a="$blocked_a $name"
      continue
    fi
    target="$AGENTS_DIR/$name"
    if [ -e "$target" ] && [ ! -L "$target" ]; then
      skipped_a="$skipped_a $name"
      continue
    fi
    if [ -L "$target" ]; then
      case "$(readlink "$target")" in
        *"cursor-plugins"*) ln -sfn "$d" "$target"; linked_a=$((linked_a+1)) ;;
        *) skipped_a="$skipped_a $name" ;;
      esac
    else
      ln -s "$d" "$target"
      linked_a=$((linked_a+1))
    fi
  done

  # Re-link claude-code harness tree into ~/.claude/skills (skip blocklisted & owned/Matt links)
  linked_c=0
  skipped_c=""
  for d in "$PSTACK_REPO/harness/pstack/claude-code/skills/"*; do
    [ -d "$d" ] || continue
    name="$(basename "$d")"
    if is_in_list "$name" "$SKIP_PSTACK_SKILLS"; then
      continue
    fi
    target="$CLAUDE_DIR/$name"
    if [ -e "$target" ] && [ ! -L "$target" ]; then
      skipped_c="$skipped_c $name"
      continue
    fi
    if [ -L "$target" ]; then
      case "$(readlink "$target")" in
        *"cursor-plugins"*) ln -sfn "$d" "$target"; linked_c=$((linked_c+1)) ;;
        *) skipped_c="$skipped_c $name" ;;
      esac
    else
      ln -s "$d" "$target"
      linked_c=$((linked_c+1))
    fi
  done

  echo "Symlinks synced: ~/.agents/skills=$linked_a (preserved:$skipped_a | skipped:$blocked_a), ~/.claude/skills=$linked_c (preserved:$skipped_c), pruned=$pruned"
fi

echo ""
echo "=== 2. Matt Pocock (mattpocock/skills) & Anthropic (anthropics/skills) ==="
if ! command -v npx >/dev/null 2>&1; then
  echo "ERROR: 'npx' (Node.js) is required to install/update mattpocock/skills and anthropics/skills." >&2
  exit 1
fi

# Limit both source and names. Never update other global installations.
check_status=0
run_skills_cli() {
  local status
  npx --yes skills@latest "$@" || {
    status=$?
    if [ "$1" != check ]; then return "$status"; fi
    # The CLI also returns 1 when updates are available. Still check both sources.
    if [ "$status" -gt "$check_status" ]; then check_status=$status; fi
  }
}

sync_upstream_skills() {
  local action="$1"
  run_skills_cli "$action" -g -y --source mattpocock/skills $REQUIRED_MATT_SKILLS \
    git-guardrails-claude-code migrate-to-shoehorn scaffold-exercises resolving-merge-conflicts
  run_skills_cli "$action" -g -y --source anthropics/skills $REQUIRED_ANTHROPIC_SKILLS
}

if [ "$CHECK_ONLY" -eq 1 ]; then
  sync_upstream_skills check
else
  if [ "$BOOTSTRAP" -eq 1 ]; then
    for s in $REQUIRED_MATT_SKILLS $REQUIRED_ANTHROPIC_SKILLS; do
      for target in "$AGENTS_DIR/$s" "$CLAUDE_DIR/$s"; do
        if [ -L "$target" ]; then
          case "$(readlink "$target")" in
            "$PSTACK_REPO"/*)
              echo "ERROR: $target is a pstack link. Resolve this name conflict before bootstrap." >&2
              exit 1
              ;;
          esac
        fi
      done
    done
    missing_matt=()
    for s in $REQUIRED_MATT_SKILLS; do
      if [ ! -f "$AGENTS_DIR/$s/SKILL.md" ]; then
        missing_matt+=("$s")
      fi
    done
    if [ "${#missing_matt[@]}" -gt 0 ]; then
      echo "Installing missing core mattpocock/skills (${#missing_matt[@]}): ${missing_matt[*]}"
      npx --yes skills@latest add mattpocock/skills -g -y --skill "${missing_matt[@]}"
    else
      echo "All 15 core mattpocock/skills already installed."
    fi

    missing_anth=()
    for s in $REQUIRED_ANTHROPIC_SKILLS; do
      if [ ! -f "$AGENTS_DIR/$s/SKILL.md" ]; then
        missing_anth+=("$s")
      fi
    done
    if [ "${#missing_anth[@]}" -gt 0 ]; then
      echo "Installing missing anthropics/skills (${#missing_anth[@]}): ${missing_anth[*]}"
      npx --yes skills@latest add anthropics/skills -g -y --skill "${missing_anth[@]}"
    else
      echo "Required anthropics/skills ($REQUIRED_ANTHROPIC_SKILLS) already installed."
    fi

    # Ensure required upstream skills are also reachable in ~/.claude/skills
    for s in $REQUIRED_MATT_SKILLS $REQUIRED_ANTHROPIC_SKILLS; do
      if [ ! -f "$AGENTS_DIR/$s/SKILL.md" ]; then
        echo "ERROR: missing required skill after bootstrap: $s" >&2
        exit 1
      fi
      if [ ! -e "$CLAUDE_DIR/$s" ]; then
        ln -s "$AGENTS_DIR/$s" "$CLAUDE_DIR/$s"
      fi
    done
  fi

  sync_upstream_skills update

  # Re-apply disable-model-invocation: true on claude-api & off-domain skills after upstream install/update
  python3 - "$AGENTS_DIR" "$OFF_DOMAIN_DMI" <<'PY'
import json, os, sys
agents_dir = sys.argv[1]
lock = os.path.join(os.path.dirname(agents_dir), ".skill-lock.json")
sources = {}
if os.path.isfile(lock):
    with open(lock, encoding="utf-8") as stream:
        sources = json.load(stream).get("skills", {})
names = sys.argv[2].split()
reapplied = []
for name in names:
    fp = os.path.join(agents_dir, name, "SKILL.md")
    if not os.path.isfile(fp):
        continue
    expected = "anthropics/skills" if name == "claude-api" else "mattpocock/skills"
    if (sources.get(name, {}).get("source") != expected or os.path.islink(fp)
            or os.path.islink(os.path.dirname(fp))):
        print("Skipping unmanaged or linked skill:", name)
        continue
    txt = open(fp, encoding="utf-8").read()
    parts = txt.split("---", 2)
    if len(parts) == 3 and "disable-model-invocation:" not in parts[1]:
        new_fm = parts[1].rstrip("\n") + "\ndisable-model-invocation: true\n"
        open(fp, "w", encoding="utf-8").write(f"---{new_fm}---{parts[2]}")
        reapplied.append(name)
if reapplied:
    print("Re-applied disable-model-invocation: true on:", " ".join(reapplied))
PY
fi

# Check for newly promoted upstream Matt skills not installed locally
if command -v gh >/dev/null 2>&1; then
  echo "Checking newly promoted upstream mattpocock/skills..."
  UPSTREAM_MATT="$(gh api "repos/mattpocock/skills/git/trees/main?recursive=1" --jq '.tree[].path' 2>/dev/null | tr -d '\r' | grep -E '^skills/(engineering|productivity)/[^/]+/SKILL\.md$' | awk -F/ '{print $3}' | sort -u || true)"
  missing=""
  for s in $UPSTREAM_MATT; do
    if [ ! -e "$AGENTS_DIR/$s" ]; then
      missing="$missing $s"
    fi
  done
  if [ -z "$UPSTREAM_MATT" ]; then
    echo "Could not verify promoted skills." >&2
  elif [ -z "$missing" ]; then
    echo "All promoted mattpocock/skills are installed locally."
  else
    echo "Newly promoted upstream mattpocock/skills not installed:$missing"
    echo "Install with: npx skills@latest add mattpocock/skills -g --skill <name>"
  fi
fi

# Copy installs carry the checker. Resolve directory links for developer checkouts.
echo "=== 3. sahapap-mode reference review ==="
script_dir="$(cd -P -- "$(dirname -- "$0")" && pwd)"
checker="$script_dir/check_references.py"
if [ ! -f "$checker" ] && [ -f "$script_dir/../../../scripts/install.sh" ]; then
  checker="$script_dir/../../../scripts/check_references.py"
fi
review_status=0
if [ -f "$checker" ]; then
  python3 -B "$checker" || review_status=$?
else
  echo "Missing reference checker. Reinstall Latest from the checkout." >&2
  review_status=1
fi
case "$review_status" in
  0) echo "No mapped reference changes." ;;
  2) echo "REVIEW REQUIRED: compare the listed changes before proposing edits. References and pins unchanged." ;;
  *) echo "Reference check incomplete. Do not assume references are current." >&2
     if [ "$check_status" -eq 0 ]; then check_status=1; fi ;;
esac
exit "$check_status"
