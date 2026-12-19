import json
import os
import re
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class InstallTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        self.env = dict(os.environ, HOME=str(self.home), PATH=f"{self.home}:/usr/bin:/bin")
        self.skills = self.home / ".agents/skills"

    def test_install_with_unrelated_auto_load_skills(self):
        docs = "\n".join(p.read_text() for p in (ROOT / "skills").rglob("*.md"))
        docs += "\n~/.agents/skills/claude-api/SKILL.md"
        for rel in re.findall(r"~/.agents/skills/([a-z0-9-]+/[A-Za-z0-9._/-]+)", docs):
            if (ROOT / "skills" / rel.split("/")[0]).is_dir():
                continue
            path = self.skills / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("---\nname: fixture\ndescription: upstream\n"
                            "disable-model-invocation: true\n---\n")
        extra = self.skills / "third-party/SKILL.md"
        extra.parent.mkdir(parents=True)
        extra.write_text("---\nname: third-party\ndescription: unrelated\n---\n")
        self.mock_upstream(0)
        for mode in ("symlink", "copy", "copy"):
            result = subprocess.run(["bash", "scripts/install.sh", "--mode", mode], cwd=ROOT,
                                    env=self.env, capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn("STATUS: CLEAN", result.stdout)
            self.assertEqual((self.skills / "sahapap-mode").is_symlink(), mode == "symlink")
            self.assertNotIn("disable-model-invocation", extra.read_text())
            preview = subprocess.run(["bash", self.skills / "update-agent-skills/scripts/update-skills.sh",
                                      "--check"], cwd=self.home, env=self.env, capture_output=True, text=True)
            self.assertEqual(preview.returncode, 0, preview.stdout + preview.stderr)
            self.assertIn("No mapped reference changes", preview.stdout)

        updater = self.home / ".cursor/skills/update-agent-skills"
        updater.unlink()
        updater.symlink_to(self.skills / "how")
        result = subprocess.run(["python3", self.skills / "update-agent-skills/scripts/check-pack.py"],
                                env=self.env, capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Cursor updater link", result.stdout + result.stderr)

    def mock_upstream(self, status):
        repo = self.home / ".local/share/cursor-plugins"
        (repo / ".git").mkdir(parents=True)
        plugin = repo / "pstack/.cursor-plugin/plugin.json"
        plugin.parent.mkdir(parents=True)
        plugin.write_text("{}")
        for base in ["pstack/skills", "harness/pstack/claude-code/skills"]:
            duplicate = repo / base / "tdd"
            duplicate.mkdir(parents=True)
            (duplicate / "SKILL.md").write_text("pstack copy")
        git = """case "$1" in
  ls-remote)
    case "$2" in
      *mattpocock*) echo "${{MATT_HEAD:-MATT_PIN}}" ;;
      *cursor*) echo CURSOR_PIN ;;
      *anthropics*) echo CLAUDE_PIN ;;
    esac ;;
  diff) printf 'skills/engineering/tdd/SKILL.md\\000' ;;
  fetch) exit "${{FETCH_STATUS:-0}}" ;;
  *) echo same ;;
esac"""
        pins = json.loads((ROOT / "upstream.lock.json").read_text())
        git = git.replace("MATT_PIN", pins["mattpocock/skills"]).replace(
            "CURSOR_PIN", pins["cursor/plugins"]).replace("CLAUDE_PIN", pins["anthropics/skills"])
        for name, script in {"git": git, "gh": "exit 1", "npx": 'echo "$@" >> "$HOME/calls"; exit {status}'}.items():
            path = self.home / name
            path.write_text("#!/bin/sh\n" + script.format(status=status) + "\n")
            path.chmod(0o755)

    def test_reference_review_is_advisory_but_failed_comparison_is_not_clean(self):
        self.mock_upstream(0)
        self.env["MATT_HEAD"] = "a" * 40
        updater = ROOT / "skills/update-agent-skills/scripts/update-skills.sh"
        for args in (["--check"], []):
            result = subprocess.run(["bash", updater, *args], env=self.env,
                                    capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn("REVIEW REQUIRED", result.stdout)
            self.assertIn("skills/engineering/tdd/SKILL.md' -> tdd", result.stdout)
        self.env["FETCH_STATUS"] = "1"
        result = subprocess.run(["bash", updater, "--check"], env=self.env,
                                capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Reference check incomplete", result.stderr)
        self.assertNotIn("No mapped reference changes", result.stdout)

    def test_updater_skips_foreign_skills_and_links(self):
        self.mock_upstream(0)
        lock = {}
        for name in ("claude-api", "setup-pre-commit", "migrate-to-shoehorn"):
            path = self.skills / name
            path.mkdir(parents=True)
            lock[name] = {"source": "mattpocock/skills" if name != "claude-api" else "other"}
            if name == "setup-pre-commit":
                (self.home / "external").write_text("---\nname: external\n---\n")
                (path / "SKILL.md").symlink_to(self.home / "external")
            else:
                (path / "SKILL.md").write_text(f"---\nname: {name}\n---\n")
        (self.home / ".agents/.skill-lock.json").write_text(json.dumps({"skills": lock}))
        subprocess.run(["bash", "skills/update-agent-skills/scripts/update-skills.sh"],
                       cwd=ROOT, env=self.env, check=True, capture_output=True)
        for name in lock:
            text = (self.skills / name / "SKILL.md").read_text()
            self.assertEqual("disable-model-invocation: true" in text, name == "migrate-to-shoehorn")

    def test_updater_scopes_commands_and_propagates_errors(self):
        self.mock_upstream(42)
        for args in (["--bootstrap"], [], ["--check"]):
            with self.subTest(args=args):
                result = subprocess.run(["bash", "skills/update-agent-skills/scripts/update-skills.sh",
                                         *args], cwd=ROOT, env=self.env, capture_output=True, text=True)
                self.assertEqual(result.returncode, 42, result.stdout + result.stderr)
                calls = (self.home / "calls").read_text().splitlines()
                (self.home / "calls").unlink()
                if args == ["--check"]:
                    self.assertIn("anthropics/skills claude-api", calls[1])
                command = calls[0]
                self.assertIn("mattpocock/skills", command)
                self.assertIn("tdd", command)
                self.assertNotIn("setup-pre-commit", command.split())
                self.assertFalse((self.skills / "tdd").is_symlink())
                self.assertFalse((self.home / ".claude/skills/tdd").is_symlink())
