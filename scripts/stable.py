#!/usr/bin/env python3
"""Build an isolated, revision-pinned installation before exposing skills."""
import argparse
if __package__:
    from . import suite
else:
    import suite
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import shutil
import subprocess
import stat
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
MATT = """code-review codebase-design diagnosing-bugs domain-modeling grilling
handoff improve-codebase-architecture pr prototype research retro tdd to-tickets
wizard writing-for-agents""".split()
EXCLUDE = {"swarm", "poteto-mode", "poteto-help", "setup-pstack", *MATT, "claude-api"}


def checkout(parent, item):
    repo, sha = item
    target = parent / repo.split("/")[0]
    def git(*args):
        return subprocess.check_output(["git", *args], cwd=target, text=True).strip()
    target.mkdir()
    git("init", "-q")
    if os.name == "nt":
        git("config", "core.longpaths", "true")
        git("config", "core.autocrlf", "false")
    git("fetch", "-q", "--depth=1", f"https://github.com/{repo}.git", sha)
    git("checkout", "-q", "--detach", "FETCH_HEAD")
    if git("rev-parse", "HEAD") != sha:
        raise SystemExit(f"Unexpected revision for {repo}")
    return target


def linked(path):
    return path.is_symlink() or (os.name == "nt" and path.is_junction())


def points_to(path, target):
    if not linked(path):
        return False
    # Compare the immediate destination, even if the current snapshot is missing.
    value = os.readlink(path)
    if os.name == "nt":
        value = value.removeprefix("\\\\?\\")
    return Path(value) == target


def link_many(pairs):
    if os.name == "nt":
        subprocess.run(["node", ROOT / "scripts/junctions.cjs"],
                       input=json.dumps(pairs, default=str), text=True, check=True)
        return
    created = []
    try:
        for path, target in pairs:
            path.symlink_to(target)
            created.append(path)
    except BaseException:
        for path in created:
            unlink(path)
        raise


def unlink(path):
    if os.name == "nt" and path.is_junction():
        path.rmdir()
    elif path.is_symlink():
        path.unlink()
    else:
        raise SystemExit(f"Refusing to remove a regular directory: {path}")


def switch(stage, current):
    pointer = stage / "activate"
    link_many([(pointer, stage)])
    if os.name != "nt" or not linked(current):
        pointer.replace(current)
        return
    # Windows cannot replace a directory junction with an existing destination.
    backup = stage / "previous"
    current.rename(backup)
    try:
        pointer.rename(current)
    except BaseException:
        backup.rename(current)
        raise
    unlink(backup)


def build(stage):
    pins = json.loads((ROOT / "upstream.lock.json").read_text())
    with ThreadPoolExecutor(3) as pool:
        sources = dict(zip(pins, pool.map(lambda item: checkout(stage, item), pins.items())))
    agents = stage / ".agents/skills"
    claude = stage / ".claude/skills"
    cursor = stage / ".cursor/skills"
    for base in (agents, claude, cursor):
        base.mkdir(parents=True)
    owned = (ROOT / "skills/update-agent-skills/scripts/owned-skills.txt").read_text().splitlines()
    for name in owned:
        shutil.copytree(ROOT / "skills" / name, agents / name, ignore=shutil.ignore_patterns(".DS_Store", "*.bak", "__pycache__"))
    upstream = []
    for name in MATT:
        source, = (sources["mattpocock/skills"] / "skills").glob(f"*/{name}/SKILL.md")
        upstream.append((agents / name, source.parent))
    api = agents / "claude-api"
    shutil.copytree(sources["anthropics/skills"] / "skills/claude-api", api)
    doc = api / "SKILL.md"
    text = doc.read_text()
    if "disable-model-invocation:" not in text.split("---", 2)[1]:
        doc.write_text(text.replace("---\n", "---\ndisable-model-invocation: true\n", 1))
    pstack = sources["cursor/plugins"]
    for path in (pstack / "pstack/skills").glob("*/SKILL.md"):
        if path.parent.name not in EXCLUDE and path.parent.name not in owned:
            upstream.append((agents / path.parent.name, path.parent))
    for dest, source in upstream:
        shutil.copytree(source, dest)
    updater = agents / "update-agent-skills"
    shutil.copy2(ROOT / "scripts/check_references.py", updater / "scripts")
    shutil.copy2(ROOT / "upstream.lock.json", updater)
    (agents / "sahapap-mode/suite.json").write_text(json.dumps(sorted(p.name for p in agents.iterdir())))
    adapter = agents / "sahapap-mode/agents/claude-code.md"
    source = pstack / "harness/pstack/claude-code/docs/harness/claude-code.md"
    adapter.write_text(
        "> Account installation. Use installed skill names without the plugin prefix. "
        "Only the skills are installed. Skip unavailable plugin agents, settings and tools. "
        "Get approval before delegating or changing any files.\n\n"
        + source.read_text(encoding="utf-8"), encoding="utf-8")
    host_links = []
    for skill in agents.iterdir():
        harness = pstack / "harness/pstack/claude-code/skills" / skill.name
        use_harness = skill.name not in EXCLUDE and skill.name not in owned and (harness / "SKILL.md").is_file()
        if use_harness:
            shutil.copytree(harness, claude / skill.name)
            guide = claude / skill.name / "SKILL.md"
            body = guide.read_text(encoding="utf-8")
            guide.write_text(body.replace("../../docs/harness/claude-code.md",
                                          "../sahapap-mode/agents/claude-code.md"), encoding="utf-8")
        else:
            host_links.append((claude / skill.name, skill))
    for name in ("sahapap-mode", "update-agent-skills"):
        host_links.append((cursor / name, agents / name))
    link_many(host_links)
    subprocess.run([sys.executable, agents / "update-agent-skills/scripts/audit-sahapap-mode.py"],
                   env=dict(os.environ, HOME=str(stage), USERPROFILE=str(stage), PYTHONUTF8="1"), check=True)
    return [p.relative_to(stage) for base in (agents, claude, cursor) for p in base.iterdir()]


def manifest(current):
    if os.path.lexists(current) and not linked(current):
        raise SystemExit(f"CONFLICT: {current}")
    previous = current / "links.json"
    entries = json.loads(previous.read_text()) if previous.is_file() else []
    if not isinstance(entries, list) or any(
        not isinstance(name, str)
        or Path(name).parent not in (Path(".agents/skills"), Path(".claude/skills"), Path(".cursor/skills"))
        or Path(name).name in ("", "..")
        or str(Path(name)) != name
        for name in entries
    ):
        raise SystemExit("Invalid links.json. Previous installation preserved.")
    return set(entries)


def uninstall(home, base, dry_run):
    current = base / "current"
    if not os.path.lexists(current):
        print("No active installation.")
        return
    entries = manifest(current)
    if not (current / "links.json").is_file():
        raise SystemExit("Missing links.json. Installation preserved.")
    for name in sorted(entries):
        dest = home / name
        if points_to(dest, current / name):
            print("Would unlink:" if dry_run else "Unlinking:", dest)
            if not dry_run:
                unlink(dest)
    if dry_run:
        print("Would unlink:", current)
    else:
        unlink(current)
    print("Snapshots preserved under", base)


def activate(home, stage, paths, dry_run):
    current = stage.parent / "current"
    old = manifest(current)
    new = {str(p) for p in paths}
    conflicts = []
    for name in sorted(new | old):
        dest = home / name
        if points_to(dest, current / name):
            continue
        if os.path.lexists(dest):
            conflicts.append(str(dest))
    if conflicts:
        raise SystemExit("CONFLICT: existing skills preserved. Use a separate profile.\n" + "\n".join(conflicts))
    if dry_run:
        print(f"Preview: {len(new)} links under {home}, {len(old - new)} retired.")
        return
    (stage / "links.json").write_text(json.dumps(sorted(new)))
    missing = [(home / name, current / name) for name in sorted(new) if not linked(home / name)]
    for dest, _ in missing:
        dest.parent.mkdir(parents=True, exist_ok=True)
    link_many(missing)
    try:
        switch(stage, current)
    except BaseException:
        for dest, target in missing:
            if points_to(dest, target):
                unlink(dest)
        raise
    for name in old - new:
        dest = home / name
        if points_to(dest, current / name):
            unlink(dest)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true", help="fetch and verify without activating")
    parser.add_argument("--plugin-cache", action="store_true",
                        help="prepare private plugin dependencies without global skill links")
    parser.add_argument("--uninstall", action="store_true", help="remove managed skills after ownership checks")
    args = parser.parse_args()
    home = Path.home()
    base = home / ".local/share/sahapap-skills"
    if args.plugin_cache:
        base = base / "plugins"
    if args.uninstall and args.plugin_cache:
        uninstall(home, base, args.dry_run)
        return
    if not args.uninstall and not shutil.which("git"):
        raise SystemExit("Install Git and reopen your terminal before installing skills.")
    base.mkdir(parents=True, exist_ok=True)
    stage = Path(tempfile.mkdtemp(prefix="release-", dir=base))
    try:
        paths = [] if args.uninstall else build(stage)
        if args.plugin_cache:
            activate(home, stage, [], args.dry_run)
        else:
            lock = base / "install.lock"
            lock.mkdir()
            try:
                suite.publish(home, stage, paths, args.dry_run, sys.modules[__name__], args.uninstall)
            finally:
                lock.rmdir()
        if args.uninstall:
            return
        if not args.plugin_cache:
            print("Skills:", sum(p.parent == Path(".agents/skills") for p in paths))
            print("Start here:", home / ".agents/skills/sahapap-mode/SKILL.md")
        if not args.dry_run:
            print("Active version:", json.loads((ROOT / "package.json").read_text())["version"])
    finally:
        if (stage / "previous").exists():
            print("Recovery files retained at", stage, file=sys.stderr)
        elif (base / "current").resolve() != stage.resolve():
            def retry_readonly(func, path, error):
                if os.name != "nt" or not isinstance(error[1], PermissionError):
                    raise error[1]
                os.chmod(path, stat.S_IWRITE)
                func(path)
            shutil.rmtree(stage, onerror=retry_readonly)


if __name__ == "__main__":
    try:
        main()
    except (OSError, subprocess.CalledProcessError) as error:
        raise SystemExit(f"Installation failed: {error}. Check GitHub access and folder permissions.")
