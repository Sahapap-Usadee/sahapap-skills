"""Check a Git index for common private artifacts. Never print matched content."""
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
RULES = {
    "absolute home path": rb"(?:/(?:Users|home)/|[A-Za-z]:\\Users\\)[\w.-]+[/\\]",
    "private key": rb"-----BEGIN [ A-Z]*PRIVATE KEY-----",
    "token": rb"\b(?:gh[pousr]_[a-zA-Z0-9]{30,}|github_pat_[a-zA-Z0-9_]{40,}|sk-[a-zA-Z0-9_-]{32,})",
    "email": rb"\b[\w.+-]+@(?!(?:[\w-]+\.)*(?:example\.(?:org|com|net|invalid)|users\.noreply\.github\.com)\b)[\w.-]+\.[a-z]{2,}\b",
}


def findings(path, content):
    if (path.name.startswith(".env") and path.name != ".env.example"
            or path.suffix in {".pem", ".p12", ".key", ".jsonl", ".bundle"}
            or path.name in {"decisions.tsv", ".DS_Store", "credentials.json"}):
        yield "private artifact"
    for label, pattern in RULES.items():
        match = re.search(pattern, content, re.I)
        if match:
            line = content.count(b"\n", 0, match.start()) + 1
            yield f"{label} at line {line}"


def main():
    def git(*args):
        return subprocess.check_output(["git", *args], cwd=ROOT)

    problems = 0
    for entry in git("ls-files", "--stage", "-z").split(b"\0"):
        if not entry:
            continue
        meta, raw_path = entry.split(b"\t", 1)
        mode, oid, _ = meta.split()
        path = Path(raw_path.decode())
        if mode not in {b"100644", b"100755"}:
            print(f"{path}: review non-regular file")
            problems += 1
            continue
        for problem in findings(path, git("cat-file", "blob", oid.decode())):
            print(f"{path}: {problem}")
            problems += 1
    print(f"Index privacy findings: {problems}")
    return int(problems > 0)


if __name__ == "__main__":
    sys.exit(main())
