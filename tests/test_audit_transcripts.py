import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "skills/no-prose/scripts/audit_transcripts.py"


class AuditTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.work = self.root / "A-rep1"
        self.work.mkdir()
        self.out = self.root / "report"
        self.log = self.root / "transcript.jsonl"
        self.rep = dict(name=self.work.name, transcript_path=str(self.log), workdir=str(self.work))
        self.event = dict(type="PLANNER_RESPONSE", model="model-1", tool_calls=[
            dict(name="run_command", args=dict(CommandLine="cat AGENTS.md .agents/rules/state.md"))
        ])
        self.log.write_text(json.dumps(self.event))

    def audit(self, *args, reps=None, model="model-1"):
        manifest = self.root / "manifest.json"
        manifest.write_text(json.dumps(dict(ablation_root=str(self.root), expected_model=model,
                                            replicates=reps if reps is not None else [self.rep])))
        return subprocess.run([sys.executable, SCRIPT, "--manifest", manifest,
                               "--out-dir", self.out, *args], capture_output=True, text=True)

    def test_missing_empty_or_broken_evidence_fails(self):
        self.log.unlink()
        for data in [None, "", "{}", json.dumps(self.event) + "\n{", '{"type":"PLANNER_RESPONSE"}']:
            with self.subTest(data=data):
                if data is not None:
                    self.log.write_text(data)
                self.assertNotEqual(self.audit().returncode, 0)
        self.assertNotEqual(self.audit(reps=[]).returncode, 0)

    def test_mixed_models_block_grading(self):
        other = self.root / "other.jsonl"
        other.write_text(json.dumps(dict(self.event, model="model-2")))
        second = dict(self.rep, name="B-rep1", transcript_path=str(other),
                      workdir=str(self.root / "B-rep1"))
        result = self.audit(reps=[self.rep, second], model=None)
        self.assertNotEqual(result.returncode, 0)

    def test_duplicate_evidence_and_wrong_target(self):
        other = self.root / "other.jsonl"
        other.write_text(self.log.read_text())
        alias = dict(self.rep, name="B-rep1")
        for second in [dict(alias, workdir=str(self.root / "B-rep1")),
                       dict(alias, transcript_path=str(other))]:
            self.assertNotEqual(self.audit(reps=[self.rep, second]).returncode, 0)
        self.assertNotEqual(self.audit(model="wrong").returncode, 0)
        self.init_git()
        self.assertNotEqual(self.audit("--emit-blinded", model="").returncode, 0)

    def init_git(self):
        def git(*args):
            subprocess.run(["git", "-c", "core.hooksPath=/dev/null", *args],
                           cwd=self.work, check=True, capture_output=True)
        git("init", "-q")
        git("-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
            "commit", "--no-gpg-sign", "--allow-empty", "-qm", "base")
        return git

    def test_committed_changes_are_not_silently_omitted(self):
        git = self.init_git()
        (self.work / "committed.dart").write_text("committed")
        git("add", ".")
        git("-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
            "commit", "--no-gpg-sign", "-qm", "unexpected commit")
        self.assertNotEqual(self.audit("--emit-blinded").returncode, 0)

    def test_relative_paths_and_blinded_git_payload(self):
        git = self.init_git()
        (self.work / "staged.dart").write_text("staged content\n  token: token,\n")
        git("add", "staged.dart")
        (self.work / "A-rep1 new.dart").write_text("untracked A-rep1\npersonalToken: 'fixture-value'\n")
        (self.work / "sample.yaml").write_text(
            'DB_PASSWORD="fixture-value"\nclient_secret: \'fixture-value\'\npassword: fixture-value\n'
        )
        result = self.audit("--emit-blinded")
        self.assertEqual(result.returncode, 0, result.stderr)
        packet = (self.out / "blinded_packets/R1.md").read_text()
        self.assertIn("+staged content", packet)
        self.assertIn("+  token: token,", packet)
        self.assertIn("untracked <REDACTED_ID>", packet)
        self.assertNotIn("A-rep1", packet)
        self.assertNotIn("fixture-value", packet)
        self.assertIn("personalToken: '<REDACTED>'", packet)
        report = json.loads((self.out / "transcript_audit.json").read_text())
        self.assertEqual(report["replicates"]["A-rep1"]["prose_opened"],
                         [".agents/rules/state.md", "AGENTS.md"])

    def test_sensitive_files_and_external_links_block_export(self):
        self.init_git()
        for name in [".env.qa", "fixture.txt", "link"]:
            with self.subTest(name=name):
                path = self.work / name
                if name == "link":
                    path.symlink_to(self.log)
                else:
                    marker = "-----BEGIN " + "PRIVATE KEY-----"
                    path.write_text(marker if name == "fixture.txt" else "dummy")
                self.assertNotEqual(self.audit("--emit-blinded").returncode, 0)
                self.assertFalse((self.out / "blinded_packets").exists())
                path.unlink()
