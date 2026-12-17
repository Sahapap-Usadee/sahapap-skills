"""Exercise the packed CLI in a disposable user profile on each supported OS."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


def smoke():
    with tempfile.TemporaryDirectory() as folder:
        tmp = Path(folder).resolve()
        home = tmp / "test profile"
        home.mkdir()
        env = dict(os.environ, HOME=str(home), USERPROFILE=str(home), PYTHONUTF8="1",
                   npm_config_cache=str(tmp / "npm-cache"))
        package = subprocess.check_output(
            [shutil.which("npm"), "pack", "--silent", "--pack-destination", str(tmp)],
            env=env, text=True).strip()

        source = "file:" + package
        version = json.loads(Path("package.json").read_text())["version"]
        if os.environ.get("GITHUB_REF") == f"refs/tags/v{version}":
            source = f"github:Sahapap-Usadee/sahapap-skills#v{version}"

        def cli(*args):
            subprocess.run([shutil.which("npx"), "--yes", source, *args],
                           cwd=tmp, env=env, check=True)

        agents = home / ".agents/skills"
        user = agents / "unrelated/notes.txt"
        user.parent.mkdir(parents=True)
        user.write_text("keep")
        cli("--dry-run")
        assert not os.path.lexists(agents / "sahapap-mode")
        cli()
        current = home / ".local/share/sahapap-skills/installed.json"
        receipt = current.read_bytes()
        cli()
        assert current.read_bytes() == receipt
        names = {p.name for p in agents.glob("*") if (p / "SKILL.md").is_file()}
        assert len(names) == 76
        assert all(not (agents / n).is_symlink() and
                   not (os.name == "nt" and (agents / n).is_junction()) for n in names)
        mode = agents / "sahapap-mode"
        assert not (mode / "references").exists()
        source_mode = Path(__file__).resolve().parents[1] / "skills/sahapap-mode"
        for doc in [source_mode / "SKILL.md", source_mode / "worker.md",
                    source_mode / "coordination.md", *source_mode.glob("playbooks/*.md")]:
            installed = mode / doc.relative_to(source_mode)
            assert installed.read_text(encoding="utf-8") == doc.read_text(encoding="utf-8"), doc
        assert "~/.agents/skills/tdd/SKILL.md" in (mode / "playbooks/bug-fix.md").read_text(encoding="utf-8")
        assert (agents / "update-agent-skills/scripts/check_references.py").is_file()
        assert (agents / "claude-api/shared/prompt-audit.md").is_file()
        docs = list((home / ".claude/skills").glob("*/SKILL.md"))
        assert len(docs) == len(names)
        adapter = "../sahapap-mode/agents/claude-code.md"
        linked = 0
        for doc in docs:
            body = doc.read_text(encoding="utf-8")
            assert "../../docs/harness/claude-code.md" not in body
            if adapter in body:
                assert (doc.parent / adapter).samefile(mode / "agents/claude-code.md")
                linked += 1
        assert linked == 10
        assert not list(current.parent.glob("release-*"))
        cli("--uninstall", "--dry-run")
        assert current.is_file()
        for host in (".agents", ".claude", ".cursor"):
            assert (home / host / "skills/sahapap-mode/SKILL.md").is_file()
        assert (agents / "arena/agents/openai.yaml").is_file()
        subprocess.run([sys.executable, agents / "update-agent-skills/scripts/audit-sahapap-mode.py"],
                       env=env, check=True)
        cli("--uninstall")
        assert not os.path.lexists(current)
        assert not os.path.lexists(agents / "sahapap-mode")
        assert user.read_text() == "keep"
        assert [p.name for p in agents.iterdir()] == ["unrelated"]


if __name__ == "__main__":
    smoke()
