from pathlib import Path
import re
import runpy
import shutil
import tempfile
import unittest

from scripts.check_references import affected

MODE = Path(__file__).resolve().parents[1] / "skills/sahapap-mode"
check = runpy.run_path(str(MODE / "scripts/check-skills.py"))["check"]


class RoutingTests(unittest.TestCase):
    def test_direct_lookup_and_missing_dependency(self):
        with tempfile.TemporaryDirectory() as folder:
            skills = Path(folder) / "skills"
            copy = skills / "sahapap-mode"
            shutil.copytree(MODE, copy)
            self.assertIn("missing specialist tdd/SKILL.md", str(check(copy)))
            for doc in [*copy.glob("*.md"), *copy.glob("playbooks/*.md")]:
                for rel in re.findall(r"`~/.agents/skills/([^`]+)`", doc.read_text()):
                    dest = skills / rel
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    dest.touch()
            self.assertEqual(check(copy), [])
            trail = skills / "show-me-your-work/SKILL.md"
            trail.unlink()
            self.assertIn("coordination.md: missing specialist show-me-your-work/SKILL.md",
                          str(check(copy)))
            trail.touch()
            guide = copy / "playbooks/bug-fix.md"
            text = guide.read_text()
            for change, reason in [
                ("\n[hidden dependency](../../outside.md)", "external link"),
                ("\n`~/.agents/skills/../outside/SKILL.md`", "invalid skill path"),
                ("\n[missing anchor](../SKILL.md#missing)", "absent section"),
                ("\nUse ~/.agents/skills/retired/SKILL.md.", "missing specialist retired/SKILL.md"),
            ]:
                guide.write_text(text + change)
                self.assertIn(reason, str(check(copy)))
            guide.write_text(text)
            (skills / "claude-api/shared/prompt-audit.md").unlink()
            self.assertIn("missing specialist claude-api/shared/prompt-audit.md", str(check(copy)))

    def test_release_assets_and_safety_boundaries(self):
        self.assertFalse((MODE / "references").exists())
        self.assertEqual({p.name for p in (MODE / "scripts").iterdir() if p.is_file() and not p.name.startswith(".")},
                         {"check-skills.py", "check-skills.sh"})
        self.assertIn("Read-only overrides cleanup", (MODE / "SKILL.md").read_text())
        self.assertIn("Keep operational, risk, and policy guardrails",
                      (MODE.parent / "no-prose/SKILL.md").read_text())

    def test_changes_name_real_skills(self):
        self.assertEqual(affected("mattpocock/skills", ["skills/engineering/tdd/tests.md"]), ["tdd"])
        self.assertEqual(affected("cursor/plugins", ["pstack/skills/principle-new/SKILL.md"]), ["principle-new"])
        self.assertEqual(affected("cursor/plugins", ["harness/pstack/claude-code/skills/architect/SKILL.md"]), ["architect"])
        self.assertEqual(affected("anthropics/skills", ["skills/claude-api/shared/prompt-audit.md"]), ["claude-api"])
        self.assertEqual(affected("cursor/plugins", ["other/README.md"]), [])
