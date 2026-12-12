"""Offline checks for the repository's Markdown and skill catalog conventions."""
import json
from pathlib import Path
import re
import subprocess
import unittest
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
MODE = SKILLS / "sahapap-mode"
README = ROOT / "README.md"


def prose(path):
    # Examples may contain literal Markdown that the renderer ignores.
    return re.sub(r"^```[^\n]*\n.*?^```[ \t]*$", "", path.read_text(), flags=re.M | re.S)


def links(path):
    for match in re.finditer(r"\]\(([^\s)]+)(?:\s+\"[^\"]*\")?\)", prose(path)):
        ref = urlsplit(match[1])
        if not ref.scheme and not ref.netloc:
            target = (path.parent / unquote(ref.path)).resolve() if ref.path else path
            yield target, unquote(ref.fragment)


def has_anchor(target, fragment):
    lines = target.read_text().splitlines()
    span = re.fullmatch(r"L(\d+)(?:-L(\d+))?", fragment)
    if span:
        return 1 <= int(span[1]) <= int(span[2] or span[1]) <= len(lines)
    for heading in re.findall(r"^#{1,6}\s+(.+)$", prose(target), re.M):
        slug = re.sub(r"[^\w -]", "", heading.strip().lower()).replace(" ", "-")
        if slug == fragment:
            return True
    return False


class CatalogTests(unittest.TestCase):
    def test_relative_links_and_fragments(self):
        for doc in ROOT.rglob("*.md"):
            if any(part in (".git", "node_modules", ".venv") for part in doc.relative_to(ROOT).parts):
                continue
            for target, anchor in links(doc):
                with self.subTest(source=doc.relative_to(ROOT), target=target, anchor=anchor):
                    self.assertTrue(target.is_relative_to(ROOT))
                    self.assertTrue(target.is_file(), f"Missing link from {doc.name}")
                    if anchor:
                        self.assertTrue(has_anchor(target, anchor), f"Unknown anchor: {anchor}")

    def test_main_skill_is_linked_before_install(self):
        intro, heading, _ = prose(README).partition("\n## Install\n")
        self.assertTrue(heading)
        self.assertRegex(intro, r"\[[^\[\]\n]+\]\(skills/sahapap-mode/SKILL\.md\)")

    def test_inventory_and_readme_cover_all_skills(self):
        docs = set(SKILLS.glob("*/SKILL.md"))
        manifest = (SKILLS / "update-agent-skills/scripts/owned-skills.txt").read_text().splitlines()
        self.assertEqual(manifest, sorted(doc.parent.name for doc in docs))
        linked = {p for p, _ in links(README) if p.name == "SKILL.md" and p.is_relative_to(SKILLS)}
        self.assertEqual(linked, docs)

    def test_all_playbooks_reachable_from_both_entry_points(self):
        directory = MODE / "playbooks"
        expected = set(directory.glob("*.md"))
        self.assertTrue(expected)
        for entry in (README, MODE / "SKILL.md"):
            with self.subTest(entry=entry.name):
                self.assertEqual({p for p, _ in links(entry) if p.parent == directory}, expected)

    def test_owned_skill_metadata(self):
        # Parse actual YAML, including folded descriptions and typed booleans.
        docs = sorted(SKILLS.glob("*/SKILL.md"))
        parsed = subprocess.run(["ruby", "-ryaml", "-rjson", "-e", """
          puts JSON.generate(ARGV.map do |file|
            header = File.read(file).split(/^---[ \\t]*$/, 3)
            abort("Invalid frontmatter in #{file}") unless header.size == 3 && header.first.empty?
            policy = File.join(File.dirname(file), "agents", "openai.yaml")
            [YAML.safe_load(header[1]), YAML.safe_load(File.read(policy))]
          end)
        """, *docs], capture_output=True, text=True)
        self.assertEqual(parsed.returncode, 0, parsed.stderr)
        names = set()
        for doc, (meta, config) in zip(docs, json.loads(parsed.stdout)):
            with self.subTest(skill=doc.parent.name):
                self.assertNotIn(meta["name"], names)
                names.add(meta["name"])
                self.assertEqual(meta["name"], doc.parent.name)
                self.assertRegex(meta["name"], r"^[a-z0-9]+(-[a-z0-9]+)*$")
                self.assertIsInstance(meta["description"], str)
                self.assertTrue(meta["description"].strip())
                self.assertIs(meta["disable-model-invocation"], True)
                self.assertIs(config["policy"]["allow_implicit_invocation"], False)

    def test_release_references(self):
        version = json.loads((ROOT / "package.json").read_text())["version"]
        first = next(line for line in (ROOT / "CHANGELOG.md").read_text().splitlines()
                     if line.startswith("## "))
        self.assertIn(f"[{version}]", first)
        self.assertTrue(first.endswith(f"/releases/tag/v{version})"))

    def test_pinned_sources(self):
        lock = json.loads((ROOT / "upstream.lock.json").read_text())
        self.assertEqual(set(lock), {"cursor/plugins", "mattpocock/skills", "anthropics/skills"})
        for sha in lock.values():
            self.assertRegex(sha, r"^[0-9a-f]{40}$")
