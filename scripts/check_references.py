"""Compare reviewed sources with upstream HEAD. No checkout, installation or edits."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
# Follow the skill directories themselves, including scripts and host adapters.
def affected(repo, files):
    owners = set()
    for file in files:
        parts = file.split("/")
        if repo == "mattpocock/skills":
            if len(parts) >= 4 and parts[0] == "skills" and parts[1] in ("engineering", "productivity"):
                owners.add(parts[2])
            elif file == "LICENSE":
                owners.add("license")
        elif repo == "cursor/plugins":
            if file.startswith("harness/pstack/claude-code/"):
                file = "pstack/" + file[len("harness/pstack/claude-code/"):]
            if file.startswith("pstack/skills/"):
                owners.add(file.split("/")[2])
            elif file == "pstack/docs/harness/claude-code.md":
                owners.add("Claude Code adapter")
            elif file == "pstack/LICENSE":
                owners.add("license")
        elif repo == "anthropics/skills":
            if file.startswith("skills/claude-api/"):
                owners.add("claude-api")
            if file in ("LICENSE", "skills/claude-api/LICENSE.txt"):
                owners.add("license")
    return sorted(owners)


def compare(repo, pin):
    url = f"https://github.com/{repo}.git"
    head = subprocess.check_output(["git", "ls-remote", url, "HEAD"], text=True).split()[0]
    if head == pin:
        print(f"{repo}: unchanged at {head[:12]}")
        return False
    with tempfile.TemporaryDirectory() as work:
        def git(*args):
            return subprocess.check_output(["git", *args], cwd=work, text=True)
        git("init", "--bare", "-q")
        git("fetch", "--no-tags", "--depth=1", "--filter=blob:none", "-q", url, pin, head)
        files = git("diff", "--no-renames", "--name-only", "-z", pin, head).split("\0")
    topics = affected(repo, files)
    print(f"{repo}: {', '.join(topics) or 'no mapped changes'}")
    for path in sorted(files):
        owners = affected(repo, [path])
        if owners:
            print(f"  {path!r} -> {', '.join(owners)}")
    print(f"https://github.com/{repo}/compare/{pin}..{head}")
    return bool(topics)


if __name__ == "__main__":
    try:
        pins = json.loads((ROOT / "upstream.lock.json").read_text())
        changes = [compare(repo, pins[repo]) for repo in ("mattpocock/skills", "cursor/plugins", "anthropics/skills")]
    except (OSError, subprocess.CalledProcessError, IndexError, ValueError, KeyError) as error:
        sys.exit(f"Upstream check incomplete: {error}")
    sys.exit(2 if any(changes) else 0)
