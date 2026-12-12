#!/usr/bin/env python3
"""Audit sahapap-mode integrity via check-pack.py plus broken-symlink checks."""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

HOME = Path.home()
CHECK_SCRIPT = Path(__file__).with_name("check-pack.py")
AGENTS_DIR = HOME / ".agents" / "skills"
CLAUDE_DIR = HOME / ".claude" / "skills"
CURSOR_DIR = HOME / ".cursor" / "skills"


def main() -> int:
    print("=== sahapap-mode Audit ===")
    if not CHECK_SCRIPT.is_file():
        print(f"ERROR: missing canonical integrity script: {CHECK_SCRIPT}")
        return 1

    res = subprocess.run([sys.executable, str(CHECK_SCRIPT)], capture_output=True, text=True)
    if res.stdout:
        print(res.stdout.strip())
    if res.stderr:
        print(res.stderr.strip(), file=sys.stderr)

    if res.returncode == 0:
        local = AGENTS_DIR / "sahapap-mode/scripts/check-skills.py"
        if subprocess.run([sys.executable, local]).returncode:
            return 1

    broken: list[str] = []
    for label, d in [
        ("~/.agents/skills", AGENTS_DIR),
        ("~/.claude/skills", CLAUDE_DIR),
        ("~/.cursor/skills", CURSOR_DIR),
    ]:
        if not d.exists():
            continue
        for entry in sorted(d.iterdir()):
            if (entry.is_symlink() or (os.name == "nt" and entry.is_junction())) and not entry.exists():
                broken.append(f"BROKEN SYMLINK in {label}: {entry.name} -> {os.readlink(entry)}")

    if broken:
        print(f"Broken symlinks ({len(broken)}):")
        for b in broken:
            print(f"  - {b}")
        return 1

    if res.returncode != 0:
        return res.returncode

    print("STATUS: CLEAN (0 errors, 0 broken symlinks)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
