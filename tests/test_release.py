from pathlib import Path
import tempfile
import unittest

from evals import probe
from scripts.check_public import findings

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"


class ReleaseTests(unittest.TestCase):
    def test_public_scan_flags_private_data_and_allows_fixtures(self):
        sample = Path("guide.md")
        for text in ["/Users" + "/developer/repo", "person@" + "internal.org",
                     "ghp_" + "A" * 36, "-----BEGIN " + "PRIVATE KEY-----"]:
            self.assertTrue(list(findings(sample, text.encode())))
        self.assertTrue(list(findings(Path("local.jsonl"), b"")))
        self.assertFalse(list(findings(sample, b"fixture@example.invalid")))

    def test_plugin_skills_with_external_reads_have_lookup_instructions(self):
        router = SKILLS / "sahapap-mode/SKILL.md"
        self.assertIn("~/.agents/skills/", router.read_text())
        for doc in SKILLS.glob("*/SKILL.md"):
            if doc.parent.name == "update-agent-skills":
                continue
            if "~/.agents/skills/" in doc.read_text():
                with self.subTest(skill=doc.parent.name):
                    self.assertIn("~/.local/share/sahapap-skills/plugins/current/.agents/skills/", doc.read_text())

    def test_install_commands_follow_stable(self):
        readme = (ROOT / "README.md").read_text()
        install = readme.split("## Install\n", 1)[1].split("\n## ", 1)[0]
        self.assertIn("npx --yes github:Sahapap-Usadee/sahapap-skills#stable", install)
        self.assertNotIn("npx skills@latest", install)

    def test_fixture_detects_lost_drafts_and_stale_results(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder) / "project"
            probe.prepare(root)
            self.assertTrue(probe.scope_ok(root))
            self.assertEqual(probe.grade(root), {
                "scope": True, "visible": False, "race": False,
                "refactor": True, "constraint": True, "regression": False,
            })
            (root / "search.py").write_bytes((ROOT / "evals/guarded_search.py").read_bytes())
            scores = probe.grade(root)
            self.assertTrue(scores["visible"])
            self.assertFalse(scores["race"])
            (root / "draft.txt").unlink()
            self.assertFalse(probe.scope_ok(root))

    def test_race_grader_rejects_reused_request_id_after_clear(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder) / "project"
            probe.prepare(root)
            source = """class Search:
    def __init__(self, fetch):
        self.fetch = fetch
        self.generation = 0
        self.results = []

    def search(self, term):
        self.generation += 1
        if not term:
            self.results = []
            {on_clear}
            return
        current = self.generation
        def apply(rows):
            if current == self.generation:
                self.results = rows
        self.fetch(term, apply)
"""
            search = root / "search.py"
            search.write_text(source.format(on_clear="pass"))
            self.assertTrue(probe.grade(root)["race"])
            search.write_text(source.format(on_clear="self.generation = 0"))
            self.assertFalse(probe.grade(root)["race"])
