#!/usr/bin/env python3
"""Audit Antigravity raw transcripts for /no-prose blinded A/B/C ablations.

Reads a JSON manifest describing replicates, audits each transcript.jsonl for
model parity, token/turn/tool cost, prose files actually opened vs never-opened
ballast, and anti-leak violations, and optionally emits anonymized blinded diff
packets (R1..RN.md + blind_key.json).

Manifest schema:
{
  "ablation_root": "/tmp/no-prose-ablation/<task>",
  "expected_model": "<resolved-model-id>",
  "forbidden_patterns": ["/abs/path/to/real-repo", "<oracle-sha>", "<ticket-id>"],
  "replicates": [
    {"name": "A-rep1", "conv_id": "<uuid>", "workdir": "/tmp/no-prose-ablation/<task>/A-rep1"}
  ]
}
"""

from __future__ import annotations

import argparse
import json
import random
import re
import subprocess
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path

BRAIN_ROOT = Path.home() / ".gemini" / "antigravity" / "brain"
PROSE_RE = re.compile(
    r"(?:^|/|[\s\x22\x27])((?:\.agents/[A-Za-z0-9_./-]+\.md)|AGENTS\.md|CLAUDE\.md|GEMINI\.md|ARCHITECTURE\.md|DESIGN\.md)\b"
)
READ_CMD_RE = re.compile(r"\b(cat|head|tail|sed|awk|nl|python3?|less|more)\b")


def unquote(val: object) -> str:
    if isinstance(val, str) and len(val) >= 2 and val[0] == '"' and val[-1] == '"':
        try:
            decoded = json.loads(val)
            return decoded if isinstance(decoded, str) else str(decoded)
        except Exception:
            return val.strip('"')
    return val if isinstance(val, str) else ""


def audit_transcript(
    rep_name: str,
    transcript_path: Path,
    forbidden_patterns: list[str],
    sibling_names: list[str],
    ablation_root: str,
) -> dict:
    if not transcript_path.is_file():
        return {"error": f"missing transcript: {transcript_path}"}

    prose_opened: set[str] = set()
    tool_counts: dict[str, int] = {}
    leaks: list[str] = []
    timestamps: list[str] = []
    models_seen: set[str] = set()
    planner_turns = 0
    total_tool_calls = 0
    input_tokens = 0
    cache_read_tokens = 0
    output_tokens = 0

    sibling_paths = [
        f"{ablation_root.rstrip('/')}/{s}" for s in sibling_names if s != rep_name
    ]

    for lineno, raw in enumerate(transcript_path.read_text().splitlines(), 1):
        if not raw.strip():
            continue
        try:
            obj = json.loads(raw)
        except json.JSONDecodeError:
            return {"error": f"invalid transcript JSON at line {lineno}"}
        if not isinstance(obj, dict):
            return {"error": f"invalid transcript record at line {lineno}"}

        ts = obj.get("created_at")
        if isinstance(ts, str):
            timestamps.append(ts)

        if obj.get("type") != "PLANNER_RESPONSE":
            continue

        planner_turns += 1
        if not isinstance(obj.get("model"), str) or not obj["model"].strip():
            return {"error": f"missing model at line {lineno}"}
        models_seen.add(obj["model"])
        input_tokens += int(obj.get("input_tokens") or 0)
        cache_read_tokens += int(obj.get("cache_read_tokens") or 0)
        output_tokens += int(obj.get("output_tokens") or 0)

        for tc in obj.get("tool_calls") or []:
            tname = str(tc.get("name", "unknown"))
            targs = tc.get("args") or {}
            total_tool_calls += 1
            tool_counts[tname] = tool_counts.get(tname, 0) + 1
            arg_str = json.dumps(targs, ensure_ascii=False)

            for fb in forbidden_patterns:
                if fb and fb in arg_str:
                    leaks.append(f"L{lineno} {tname}: referenced forbidden {fb!r}")
            for sp in sibling_paths:
                if sp in arg_str:
                    leaks.append(f"L{lineno} {tname}: referenced sibling {sp}")

            if tname == "read_file":
                p = unquote(targs.get("Path", ""))
                pm = PROSE_RE.search(p)
                if pm:
                    prose_opened.add(pm.group(1))
            elif tname == "run_command":
                cmd = unquote(targs.get("CommandLine", ""))
                if READ_CMD_RE.search(cmd):
                    for pm in PROSE_RE.finditer(cmd):
                        prose_opened.add(pm.group(1))

    if not planner_turns:
        return {"error": "no planner responses"}
    if len(models_seen) != 1:
        return {"error": "model changed within transcript"}

    duration_sec = None
    if len(timestamps) >= 2:
        try:
            t0 = datetime.fromisoformat(timestamps[0].replace("Z", "+00:00"))
            t1 = datetime.fromisoformat(timestamps[-1].replace("Z", "+00:00"))
            duration_sec = round((t1 - t0).total_seconds(), 1)
        except Exception:
            pass

    return {
        "models": sorted(models_seen),
        "planner_turns": planner_turns,
        "total_tool_calls": total_tool_calls,
        "tool_counts": tool_counts,
        "input_tokens": input_tokens,
        "cache_read_tokens": cache_read_tokens,
        "output_tokens": output_tokens,
        "duration_sec": duration_sec,
        "prose_opened": sorted(prose_opened),
        "leaks": leaks,
    }


def list_workspace_prose(workdir: Path) -> list[str]:
    if not workdir.is_dir():
        return []
    out: list[str] = []
    for p in sorted(workdir.rglob("*.md")):
        rel = p.relative_to(workdir)
        if rel.parts[0] in (".agents", "AGENTS.md", "CLAUDE.md", "GEMINI.md", "ARCHITECTURE.md", "DESIGN.md"):
            out.append(str(rel))
    return out


SENSITIVE_FILE = re.compile(
    r"(?i)(?:^|/)(?:\.env(?:\..*)?|id_(?:rsa|ed25519)|credentials\.json|"
    r".*\.(?:key|pem|p12|pfx|jks|keystore))$"
)
SENSITIVE_TEXT = re.compile(
    r"(?i)-----BEGIN [^\n]*PRIVATE KEY-----|\bbearer\s+[\w.~-]+|"
    r"\b\d{13}\b|\b(?:gh[pousr]_|github_pat_|sk-)[\w-]{12,}"
)
SECRET_KEY = r"(?:[\w-]*[_-])?(?:password|secret|api[_-]?key|(?:access|refresh|personal)?[_-]?token|citizen[_-]?id)"
SECRET_LITERAL = re.compile(
    rf"""(?i)(\b{SECRET_KEY}['"]?[ \t]*[:=][ \t]*)(['"])(?:\\.|(?!\2)[^\\\n])*\2"""
)
SECRET_ASSIGNMENT = re.compile(
    rf"""(?im)^([+\- \t]*?(?:export[ \t]+)?{SECRET_KEY}[ \t]*[:=][ \t]*)"""
    rf"""(?![A-Za-z_]\w*(?:\(|,[ \t]*$))[^\s'"<=].*$"""
)


def packet_body(label: str, wd: Path, ignore: list[str]) -> str:
    def git(*args: str) -> str:
        return subprocess.check_output(
            ["git", "--literal-pathspecs", "-c", "core.quotePath=false", *args],
            cwd=wd, text=True, encoding="utf-8",
        )

    def paths(*args: str) -> list[str]:
        return [f for f in git(*args).split("\0") if f and not any(x in f for x in ignore)]

    if Path(git("rev-parse", "--show-toplevel").strip()).resolve() != wd.resolve():
        raise ValueError(f"{label}: expected a standalone checkout")
    if git("rev-list", "--count", "HEAD").strip() != "1":
        raise ValueError(f"{label}: expected exactly one orphan baseline commit")
    diff = ("diff", "--no-ext-diff", "--no-textconv", "--no-renames", "HEAD")
    tracked = paths(*diff, "--name-only", "-z")
    new = paths("ls-files", "--others", "--exclude-standard", "-z")
    changed = tracked + new
    for name in changed:
        path = wd / name
        if SENSITIVE_FILE.search(name) or path.is_symlink() or not path.resolve().is_relative_to(wd.resolve()):
            raise ValueError(f"{label}: unsafe file in submission")
    parts = [f"# Blinded Submission {label}", f"- Changed files ({len(changed)}): {', '.join(changed)}"]
    if tracked:
        stat = git(*diff, "--shortstat", "--", *tracked).strip()
        patch = git(*diff, "--", *tracked)
        patch = re.sub(r"^index [0-9a-f]+\.\.[0-9a-f]+.*\n", "", patch, flags=re.M)
        parts += [f"- Tracked diff stat: {stat}", f"## Unified Diff\n\n```diff\n{patch}```"]
    if new:
        parts.append("## New Untracked Files")
    for name in new:
        path = wd / name
        if not path.is_file():
            raise ValueError(f"{label}: expected regular file")
        content = path.read_text(encoding="utf-8")
        parts.append(f"### `{name}`\n\n```{path.suffix[1:]}\n{content}\n```")
    return "\n\n".join(parts) + "\n"


def emit_blinded_packets(
    replicates: list[dict],
    out_dir: Path,
    ablation_root: str,
    seed: int,
    ignore_substrings: list[str],
) -> None:
    rng = random.Random(seed)
    names = [r["name"] for r in replicates]
    rng.shuffle(names)
    blind_key = {f"R{i + 1}": name for i, name in enumerate(names)}
    pkt_dir = out_dir / "blinded_packets"
    key_file = out_dir / "blind_key.json"
    if pkt_dir.exists() or key_file.exists():
        raise ValueError("use a fresh output directory for blinded evidence")

    workdirs = {r["name"]: Path(r["workdir"]) for r in replicates}
    ids = re.compile("|".join(re.escape(n) for n in sorted(names, key=len, reverse=True)))
    packets = {}
    for label, rep_name in blind_key.items():
        body = packet_body(label, workdirs[rep_name], ignore_substrings)
        for wd in workdirs.values():
            body = body.replace(str(wd.resolve()), "<WORKDIR>").replace(str(wd), "<WORKDIR>")
        if ablation_root:
            body = body.replace(ablation_root, "<ROOT>")
        body = ids.sub("<REDACTED_ID>", body)
        body = SECRET_LITERAL.sub(r"\1\2<REDACTED>\2", body)
        if any(m[0][len(m[1]):].startswith(("|", ">")) for m in SECRET_ASSIGNMENT.finditer(body)):
            raise ValueError(f"{label}: multiline credential in submission")
        body = SECRET_ASSIGNMENT.sub(r"\1<REDACTED>", body)
        if SENSITIVE_TEXT.search(body) or "\0" in body:
            raise ValueError(f"{label}: possible secret, sensitive data or binary content")
        packets[label] = body

    pkt_dir.mkdir()
    key_file.write_text(json.dumps(blind_key, indent=2))
    for label, body in packets.items():
        (pkt_dir / f"{label}.md").write_text(body)


def main() -> int:
    ap = argparse.ArgumentParser(description="Audit raw ablation transcripts & emit blinded packets.")
    ap.add_argument("--manifest", required=True, type=Path, help="Path to ablation manifest JSON")
    ap.add_argument("--out-dir", required=True, type=Path, help="Directory for audit summary & blinded packets")
    ap.add_argument("--emit-blinded", action="store_true", help="Also generate R1..RN blinded diff packets")
    ap.add_argument("--seed", type=int, default=20261209, help="Deterministic shuffle seed for blind_key.json")
    args = ap.parse_args()

    manifest = json.loads(args.manifest.read_text())
    ablation_root = manifest.get("ablation_root", "")
    forbidden = list(manifest.get("forbidden_patterns") or [])
    ignore_sub = list(manifest.get("ignore_diff_substrings") or ["xcshareddata/swiftpm/"])
    replicates = list(manifest["replicates"])
    sibling_names = [r["name"] for r in replicates]

    if not replicates or len(set(sibling_names)) != len(replicates) or not all(sibling_names):
        ap.error("expected at least one replicate with unique nonempty names")
    expected = manifest.get("expected_model")
    if args.emit_blinded and (not isinstance(expected, str) or not expected.strip()):
        ap.error("expected_model must name the resolved model for blinded export")
    args.out_dir.mkdir(parents=True, exist_ok=True)
    report: dict[str, dict] = {}
    opened_by_cond: dict[str, Counter] = {}
    all_prose_by_cond: dict[str, list[str]] = {}
    total_leaks = 0
    errors = []
    models = set()
    transcripts = set()
    workdirs = set()

    for rep in replicates:
        name = rep["name"]
        tpath = Path(rep["transcript_path"]) if "transcript_path" in rep else (
            BRAIN_ROOT / rep["conv_id"] / ".system_generated" / "logs" / "transcript.jsonl"
        )
        tpath = tpath.resolve()
        if tpath in transcripts:
            errors.append(f"{name}: repeated transcript")
        transcripts.add(tpath)
        if "workdir" in rep:
            wd = Path(rep["workdir"]).resolve()
            if wd in workdirs:
                errors.append(f"{name}: repeated workdir")
            workdirs.add(wd)
        elif args.emit_blinded:
            errors.append(f"{name}: no workdir specified")
        try:
            res = audit_transcript(name, tpath, forbidden, sibling_names, ablation_root)
        except (OSError, ValueError, TypeError, AttributeError) as exc:
            res = {"error": f"unreadable or invalid transcript ({type(exc).__name__})"}
        if "error" in res:
            errors.append(f"{name}: {res['error']}")
        models.update(res.get("models", []))
        report[name] = res
        leaks = res.get("leaks") or []
        total_leaks += len(leaks)

        cond = name.split("-")[0]
        opened_by_cond.setdefault(cond, Counter())
        for f in res.get("prose_opened") or []:
            opened_by_cond[cond][f] += 1
        if cond not in all_prose_by_cond and "workdir" in rep:
            all_prose_by_cond[cond] = list_workspace_prose(Path(rep["workdir"]))

        print(
            f"{name:8s} | models={res.get('models')} turns={res.get('planner_turns')} "
            f"tools={res.get('total_tool_calls')} in={res.get('input_tokens')} "
            f"cache={res.get('cache_read_tokens')} out={res.get('output_tokens')} "
            f"dur={res.get('duration_sec')}s opened={len(res.get('prose_opened') or [])} "
            f"leaks={len(leaks)}"
        )

    never_opened = {
        cond: [f for f in files if f not in opened_by_cond.get(cond, {})]
        for cond, files in all_prose_by_cond.items()
    }
    if len(models) > 1:
        errors.append("different models across replicates")
    if expected and models != {expected}:
        errors.append("model differs from expected_model")
    out_payload = {"replicates": report, "never_opened_by_condition": never_opened,
                   "total_leaks": total_leaks, "errors": errors}
    (args.out_dir / "transcript_audit.json").write_text(json.dumps(out_payload, indent=2))

    if errors or total_leaks:
        print("\n".join(errors) or f"Audit found {total_leaks} leaks", file=sys.stderr)
        return 1
    if args.emit_blinded:
        try:
            emit_blinded_packets(replicates, args.out_dir, ablation_root, args.seed, ignore_sub)
        except (ValueError, OSError, subprocess.CalledProcessError) as exc:
            print(f"Packet export failed: {exc}", file=sys.stderr)
            return 1

    print(f"Wrote {args.out_dir / 'transcript_audit.json'} (total_leaks={total_leaks})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
