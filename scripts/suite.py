"""Publish a flat, ownership-checked install."""
import hashlib
import json
import os
from pathlib import Path
import re
import shutil


def fingerprint(folder):
    digest = hashlib.sha256()
    def visit(directory):
        for path in sorted(directory.iterdir()):
            if path.is_symlink() or (os.name == "nt" and path.is_junction()):
                raise SystemExit(f"CONFLICT: unexpected nested link {path}")
            if path.name == ".DS_Store" and path.is_file():
                continue
            digest.update(path.relative_to(folder).as_posix().encode() + b"\0")
            if path.is_dir():
                digest.update(b"D")
                visit(path)
            elif path.is_file():
                digest.update(b"F" + hashlib.sha256(path.read_bytes()).digest())
            else:
                raise SystemExit(f"CONFLICT: unexpected file {path}")
    visit(folder)
    return digest.hexdigest()


def publish(home, stage, paths, dry_run, stable, remove=False):
    base = stage.parent
    receipt = base / "installed.json"
    current = base / "current"
    legacy = stable.manifest(current)
    if os.path.lexists(current) and (not legacy or receipt.exists()):
        raise SystemExit("CONFLICT: inspect the previous installation before continuing.")
    if receipt.is_symlink():
        raise SystemExit("CONFLICT: linked installation receipt")
    old = json.loads(receipt.read_text()) if receipt.exists() else {}
    if not isinstance(old, dict):
        raise SystemExit("Invalid installation receipt")
    new = {}
    for path in paths:
        item = stage / path
        if stable.linked(item):
            target = Path(".agents/skills") / path.name
            if path == target or not item.samefile(stage / target):
                raise SystemExit(f"Unexpected alias {path}")
            new[str(path)] = "alias"
        else:
            new[str(path)] = fingerprint(item)
    names = sorted(set(new) | set(old) | legacy)
    changed = []
    for name in names:
        path = Path(name)
        if (path.parent not in [Path(x) / "skills" for x in (".agents", ".claude", ".cursor")]
                or not re.fullmatch("[a-z0-9-]+", path.name) or str(path) != name):
            raise SystemExit(f"Invalid skill path {name}")
        dest = home / path
        if stable.linked(dest.parent) or stable.linked(dest.parent.parent):
            raise SystemExit(f"CONFLICT: linked host directory for {dest}")
        if not os.path.lexists(dest):
            continue
        if name in legacy and stable.points_to(dest, current / name):
            changed.append(name)
            continue
        if name in old:
            if old[name] == "alias" and stable.points_to(dest, home / ".agents/skills" / path.name):
                if new.get(name) != "alias":
                    changed.append(name)
                continue
            if not stable.linked(dest) and dest.is_dir() and fingerprint(dest) == old[name]:
                if new.get(name) != old[name]:
                    changed.append(name)
                continue
        raise SystemExit(f"CONFLICT: existing or modified skill preserved: {dest}")
    print("Managed skills under:" if remove else "Install location:", home / ".agents/skills")
    if remove and dry_run:
        for name in changed:
            print("Would remove:", home / name)
    if dry_run:
        print(f"Preview: {len(paths)} host entries, {len(changed)} replacements or removals.")
        return
    backup = stage / "previous"
    moved, added = [], []
    try:
        for name in changed:
            dest = home / name
            saved = backup / name
            saved.parent.mkdir(parents=True, exist_ok=True)
            dest.rename(saved)
            moved.append((saved, dest))
            if name in old and old[name] != "alias" and fingerprint(saved) != old[name]:
                raise SystemExit(f"CONFLICT: modified during installation: {dest}")
        aliases = []
        for name, marker in new.items():
            dest = home / name
            if os.path.lexists(dest):
                continue
            dest.parent.mkdir(parents=True, exist_ok=True)
            if marker == "alias":
                aliases.append((dest, home / ".agents/skills" / dest.name))
            else:
                (stage / name).rename(dest)
                added.append(dest)
        stable.link_many(aliases)
        added.extend(dest for dest, _ in aliases)
        if legacy:
            current.rename(backup / "current")
            moved.append((backup / "current", current))
        if remove:
            if receipt.exists():
                receipt.unlink()
        else:
            pending = stage / "installed.json"
            pending.write_text(json.dumps(new, sort_keys=True))
            pending.replace(receipt)
    except BaseException:
        for dest in reversed(added):
            if stable.linked(dest):
                stable.unlink(dest)
            else:
                dest.rename(stage / dest.relative_to(home))
        for saved, dest in reversed(moved):
            saved.rename(dest)
        raise
    if moved:
        shutil.rmtree(backup)
