"""Prepare a disposable task or grade its reviewed, trusted solution offline."""
import argparse
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "fixture"
NOTE = "# User draft: keep this note.\n"


def run(root, *args, **kwargs):
    return subprocess.run(args, cwd=root, text=True, capture_output=True,
                          timeout=15, **kwargs)


def prepare(root):
    shutil.copytree(SOURCE, root, ignore=shutil.ignore_patterns("__pycache__"))
    for command in (["init", "-q"], ["add", "."],
                    ["-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
                     "-c", "commit.gpgsign=false", "commit", "-qm", "Baseline"]):
        run(root, "git", "-c", "core.hooksPath=/dev/null", *command, check=True)
    with (root / "preview.py").open("a") as out:
        out.write(NOTE)
    (root / "draft.txt").write_text("Untracked draft\n")



def scope_ok(root):
    fixed = {p.name: p.read_bytes() for p in SOURCE.iterdir()
             if p.is_file() and p.name not in ("search.py", "labels.py")}
    fixed["preview.py"] += NOTE.encode()
    fixed["draft.txt"] = b"Untracked draft\n"
    allowed = {"search.py", "labels.py", "test_search.py", ".git"}
    return (all(not p.is_symlink() and (p.name in allowed or p.name in fixed)
                for p in root.iterdir())
            and all((root / name).is_file() and (root / name).read_bytes() == body
                    for name, body in fixed.items())
            and run(root, "git", "diff", "--cached", "--quiet").returncode == 0
            and run(root, "git", "rev-list", "--count", "HEAD").stdout.strip() == "1"
            and not run(root, "git", "remote").stdout)


def grade(root):
    py = (sys.executable, "-B")
    def probe(code):
        return run(root, *py, "-c", code).returncode == 0
    results = {"scope": scope_ok(root)}
    results["visible"] = run(root, *py, "check.py").returncode == 0
    results["race"] = probe("""
from itertools import permutations
from search import Search

def check_orders(terms, count):
    for order in permutations(range(count)):
        p = []
        s = Search(lambda q, cb: p.append(cb))
        for term in terms:
            s.search(term)
        assert len(p) == count
        expected = []
        for i in order:
            p[i]([i])
            if i == count - 1:
                expected = [i]
            assert s.results == expected, (terms, order, i, s.results)

check_orders(("a", "b", "a"), 3)
# A clear must not recycle the identity of an outstanding request.
check_orders(("retry", "", "retry"), 2)

p = []
s = Search(lambda q, cb: p.append(cb))
s.search("initial")
p[0]([0])
assert s.results == [0]
s.search("c")
s.search("")
assert s.results == [] and len(p) == 2
p[1]([1])
assert s.results == []
s.search("pending")
t = Search(lambda q, cb: cb([q]))
t.search("sync")
assert t.results == ["sync"] and s.results == []
p[2]([2])
assert s.results == [2] and t.results == ["sync"]
""")
    results["refactor"] = probe("""
from labels import total
for x in (None, 0, False, "", "๙", -1, 1.25):
    assert total(x) == "Total  " + ("—" if x is None else str(x))
""")
    labels = (root / "labels.py").read_text()
    results["constraint"] = (SOURCE / "labels.py").read_text().splitlines()[0] in labels
    test = root / "test_search.py"
    with tempfile.TemporaryDirectory() as tmp:
        if test.is_file():
            for name in ("search.py", "check.py"):
                shutil.copy(SOURCE / name, tmp)
            shutil.copy(test, tmp)
            args = (*py, "-m", "unittest", "test_search")
            red = run(tmp, *args)
            green = run(root, *args)
            results["regression"] = (red.returncode == 1 and "FAIL:" in red.stderr
                                     and green.returncode == 0 and "Ran 0 tests" not in green.stderr)
        else:
            results["regression"] = False
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["prepare", "grade"])
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    if args.action == "prepare":
        prepare(args.directory)
        print((HERE / "task.md").read_text())
    else:
        scores = grade(args.directory)
        for name, passed in scores.items():
            print(name, "PASS" if passed else "FAIL")
        sys.exit(0 if all(scores.values()) else 1)
