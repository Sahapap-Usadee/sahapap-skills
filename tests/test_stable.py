import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from scripts import stable


class StableTests(unittest.TestCase):
    def test_conflict_preserves_existing_install_and_unrelated_skill(self):
        with tempfile.TemporaryDirectory() as folder:
            home = Path(folder)
            skill = Path(".agents/skills/how")
            first, second = home / "first", home / "second"
            for stage in (first, second):
                (stage / skill).mkdir(parents=True)
            stable.activate(home, first, [skill], False)
            conflict = skill.with_name("other")
            (home / conflict).mkdir()
            with self.assertRaisesRegex(SystemExit, "CONFLICT"):
                stable.activate(home, second, [skill, conflict], False)
            self.assertTrue((home / skill).samefile(first / skill))
            self.assertFalse((home / conflict).is_symlink())
            stable.activate(home, second, [skill], False)
            self.assertTrue((home / skill).samefile(second / skill))

    def test_upgrade_and_rollback_reconcile_managed_links_only(self):
        with tempfile.TemporaryDirectory() as folder:
            home = Path(folder)
            shared = Path(".agents/skills/shared")
            new = Path(".agents/skills/new")
            foreign = home / ".agents/skills/external"
            foreign.mkdir(parents=True)
            for version, paths in (("old", [shared]), ("next", [shared, new]),
                                   ("rollback", [shared])):
                stage = home / version
                for path in paths:
                    (stage / path).mkdir(parents=True)
                stable.activate(home, stage, paths, False)
                self.assertTrue((home / shared).samefile(stage / shared))
                self.assertEqual(os.path.lexists(home / new), new in paths)
                self.assertTrue(foreign.is_dir())
                self.assertFalse(foreign.is_symlink())

    def test_uninstall_preserves_snapshots_and_user_replacements(self):
        with tempfile.TemporaryDirectory() as folder:
            home = Path(folder)
            stage = home / "first"
            paths = [Path(".agents/skills/how"), Path(".claude/skills/how")]
            for path in paths:
                (stage / path).mkdir(parents=True)
            stable.activate(home, stage, paths, False)
            managed, replaced = [home / path for path in paths]
            stable.unlink(replaced)
            replaced.mkdir()
            stable.uninstall(home, home, True)
            self.assertTrue(managed.is_dir())
            stable.uninstall(home, home, False)
            self.assertFalse(os.path.lexists(managed))
            self.assertTrue(replaced.is_dir())
            self.assertTrue((stage / paths[0]).is_dir())

    def test_link_failure_rolls_back_only_links_created_in_batch(self):
        import subprocess
        with tempfile.TemporaryDirectory() as folder:
            home = Path(folder)
            target, existing, first = home / "target", home / "existing", home / "first"
            target.mkdir()
            existing.mkdir()
            with self.assertRaises((OSError, subprocess.CalledProcessError)):
                stable.link_many([(first, target), (existing, target)])
            self.assertFalse(os.path.lexists(first))
            self.assertTrue(existing.is_dir())

    def test_invalid_previous_manifest_cannot_retire_foreign_links(self):
        with tempfile.TemporaryDirectory() as folder:
            home = Path(folder)
            first, second = home / "first", home / "second"
            first.mkdir()
            second.mkdir()
            stable.activate(home, first, [], False)
            (first / "links.json").write_text('[".agents/skills/../../other"]')
            with self.assertRaisesRegex(SystemExit, "Invalid links"):
                stable.activate(home, second, [], False)
            self.assertTrue((home / "current").samefile(first))

    def test_install_survives_aliased_home_and_dry_run(self):
        def build(stage):
            path = Path(".agents/skills/how")
            (stage / path).mkdir(parents=True)
            return [path]
        with tempfile.TemporaryDirectory() as folder:
            alias = Path(folder) / "alias"
            stable.link_many([(alias, Path(folder))])
            with patch.dict(os.environ, HOME=str(alias), USERPROFILE=str(alias)), patch.object(stable, "build", build):
                link = alias / ".agents/skills/how"
                with patch("sys.argv", ["stable", "--dry-run"]):
                    stable.main()
                    self.assertFalse(os.path.lexists(link))
                with patch("sys.argv", ["stable"]):
                    stable.main()
                    self.assertTrue(link.is_dir())

    def test_plugin_cache_does_not_publish_global_skills(self):
        with tempfile.TemporaryDirectory() as folder, patch.dict(os.environ, HOME=folder, USERPROFILE=folder):
            with patch.object(stable, "build", return_value=[".agents/skills/how"]), \
                    patch("sys.argv", ["stable", "--plugin-cache"]):
                stable.main()
            self.assertFalse((Path(folder) / ".agents").exists())
            self.assertTrue((Path(folder) / ".local/share/sahapap-skills/plugins/current").is_dir())

    def test_plugin_versions_and_sources_match_release(self):
        import json
        def read(path):
            return json.loads((stable.ROOT / path).read_text())
        package = read("package.json")
        for host in ("claude", "cursor", "codex"):
            meta = read(f".{host}-plugin/plugin.json")
            for key in ("name", "version"):
                self.assertEqual(meta[key], package[key])
        for folder in (".claude-plugin", ".agents/plugins"):
            entry, = read(f"{folder}/marketplace.json")["plugins"]
            self.assertEqual(entry["name"], package["name"])
            source = entry["source"]
            self.assertEqual(source if isinstance(source, str) else source["path"], "./")
        self.assertEqual(read(".claude-plugin/marketplace.json")["plugins"][0]["version"], package["version"])

    def test_flat_upgrade_preserves_edits_and_rolls_back_link_failure(self):
        with tempfile.TemporaryDirectory() as folder:
            home = Path(folder)
            base = home / "state"
            skill = Path(".agents/skills/how")
            alias = Path(".claude/skills/how")
            def stage(name):
                root = base / name
                (root / skill).mkdir(parents=True)
                (root / skill / "SKILL.md").write_text(name)
                (root / alias).parent.mkdir(parents=True)
                stable.link_many([(root / alias, root / skill)])
                return root
            first = stage("old")
            stable.activate(home, first, [skill, alias], False)
            stable.suite.publish(home, stage("one"), [skill, alias], False, stable)
            self.assertFalse(stable.linked(home / skill))
            self.assertTrue((home / alias).samefile(home / skill))
            self.assertTrue((first / skill).exists())
            doc = home / skill / "SKILL.md"
            doc.write_text("edited")
            for remove in (True, False):
                with self.assertRaisesRegex(SystemExit, "CONFLICT"):
                    stable.suite.publish(home, stage(str(remove)), [] if remove else [skill, alias],
                                         False, stable, remove)
                self.assertEqual(doc.read_text(), "edited")
            doc.write_text("one")
            candidate = stage("two")
            with patch.object(stable, "link_many", side_effect=OSError("simulate failure")):
                with self.assertRaises(OSError):
                    stable.suite.publish(home, candidate, [skill, alias], False, stable)
            self.assertEqual(doc.read_text(), "one")
            self.assertTrue((home / alias).samefile(home / skill))
            self.assertFalse((candidate / "previous" / skill).exists())

    def test_flat_install_leaves_unmanaged_name_alone(self):
        with tempfile.TemporaryDirectory() as folder:
            home = Path(folder)
            stage = home / "state/stage"
            skill = Path(".agents/skills/how")
            for root in (home, stage):
                (root / skill).mkdir(parents=True)
            with self.assertRaisesRegex(SystemExit, "CONFLICT"):
                stable.suite.publish(home, stage, [skill], False, stable)
            self.assertTrue((home / skill).is_dir())
