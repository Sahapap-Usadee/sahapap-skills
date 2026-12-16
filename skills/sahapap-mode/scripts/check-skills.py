#!/usr/bin/env python3
"""Offline integrity check for the installed suite (Python 3.9+)."""
from pathlib import Path
import json
import re
import sys
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
PLAYBOOKS = {"bug-fix", "feature", "investigation", "learn-and-harden",
             "multi-phase-plan", "refactoring", "review-and-pr"}


def check(root, skills=None):
    root = root.resolve()
    router = root / "SKILL.md"
    problems = []
    if not router.is_file():
        return ["Missing SKILL.md"]
    text = router.read_text(encoding="utf-8")
    header = text.split("---", 2)
    if len(header) != 3 or not all(re.search(rx, header[1], re.M) for rx in
            (r"^name: sahapap-mode$", r"^description: \S", r"^disable-model-invocation: true$")):
        problems.append("Invalid router metadata")
    policy = root / "agents/openai.yaml"
    if not policy.is_file() or not re.search(r"^ +allow_implicit_invocation: false$",
                                               policy.read_text(encoding="utf-8"), re.M):
        problems.append("Missing explicit-only agent policy")
    if set(re.findall(r"\]\(playbooks/([a-z-]+)\.md\)", text)) != PLAYBOOKS:
        problems.append("Expected seven playbook links")
    principles = text.partition("## Core principles\n")[2].split("\n## ", 1)[0]
    if len(re.findall(r"^- ", principles, re.M)) != 6:
        problems.append("Expected six core principles")

    suite = root / "suite.json"
    if skills is None:
        installed = Path.home() / ".agents/skills"
        skills = installed if (installed / root.name).resolve() == root else root.parent
    if (root / "references").exists():
        problems.append("Unexpected duplicate specialist guides")
    if suite.is_file():
        for name in json.loads(suite.read_text()):
            if not re.fullmatch("[a-z0-9-]+", name):
                problems.append("Invalid suite entry")
                continue
            target = skills / name / "SKILL.md"
            if not target.is_file():
                problems.append(f"Missing specialist: {name}")
    visited = set()
    todo = [router]
    if suite.is_file():
        adapter = root / "agents/claude-code.md"
        if not adapter.is_file():
            problems.append("Missing Claude adapter")
        visited.add(adapter)
    while todo:
        doc = todo.pop()
        if doc in visited:
            continue
        visited.add(doc)
        if doc.suffix != ".md":
            continue
        body = doc.read_text(encoding="utf-8")
        for quoted, bare in re.findall(r"`~/\.agents/skills/([^`]+)`|~/\.agents/skills/([^\s`]+)", body):
            rel = quoted or bare.rstrip(".,;:!?)")
            if not re.fullmatch(r"[a-z0-9-]+/SKILL\.md|claude-api/shared/prompt-audit\.md", rel):
                problems.append(f"{doc.name}: invalid skill path {rel}")
            elif not (skills / rel).is_file():
                problems.append(f"{doc.name}: missing specialist {rel}")
        for link in re.findall(r"\]\(([^)]+)\)", body):
            if link.startswith("https://"):
                continue
            path, _, anchor = unquote(link).partition("#")
            dest = (doc.parent / path).resolve() if path else doc
            if not dest.is_relative_to(root) or not dest.is_file():
                problems.append(f"{doc.name}: missing or external link {link}")
                continue
            if anchor:
                headings = re.findall(r"^#+ (.+)$", dest.read_text(encoding="utf-8"), re.M)
                if anchor not in {h.lower().replace(" ", "-") for h in headings}:
                    problems.append(f"{doc.name}: absent section {link}")
            todo.append(dest)
    for path in root.rglob("*"):
        if path.is_symlink():
            problems.append(f"Unexpected link inside skill: {path.relative_to(root)}")
        elif path.is_file() and path.suffix == ".md" and (path not in visited or
                (path.name == "SKILL.md" and path != router)):
            problems.append(f"Unreachable or nested instructions: {path.relative_to(root)}")
    return problems


if __name__ == "__main__":
    errors = check(ROOT)
    if errors:
        sys.exit("\n".join(errors))
    print("PASS: sahapap-mode, 7 playbooks, 6 core principles, all linked files resolved.")
