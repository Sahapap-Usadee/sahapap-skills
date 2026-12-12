---
name: show-me-your-work
description: "Keep a reviewable decision trail for long-running or unattended work: an append-only TSV log with one row per decision (what, why, evidence, result) audited against the transcript."
disable-model-invocation: true
---

# Show me your work

In the optional plugin bundle, resolve global skill paths against sibling skills first, then `~/.local/share/sahapap-skills/plugins/current/.agents/skills/`. Pass resolved paths to workers. Report missing dependencies without installing them.

Keep one canonical append-only decision log.

## Format

A single TSV file, one row per decision. Cells stay single-line. Evidence is a pointer (`commit SHA`, PR #, `file:line`, artifact/log/screenshot path), never prose.

Start from `references/decision-log-template.tsv` (columns: `ts`, `phase`, `decision`, `why`, `evidence`, `result`).

## Logging a row

Write plain, concrete entries (apply `~/.agents/skills/unslop/SKILL.md`). Use `scripts/log.sh <logfile> <phase> <decision> <why> <evidence> <result>` — it stamps ISO8601 `ts`, initializes the header, strips tabs/newlines, and neutralizes formula-leading characters (`=`, `+`, `-`, `@`).

Log decision points and checkpoints, not every action: a fork chosen, a unit verified, a pivot or revert with its trigger, a blocker surfaced, or a gate fixed. When a new conversation or replacement agent appends to an existing log, its first row uses phase `start` (recording the prior `ts` range it did not write and its own run/agent id).

## Where it lives & rules

- Keep at `decisions.tsv` or `.audit/<task-slug>.tsv` (uncommitted by default; commit when reviewers need the trail to trust an ambitious PR).
- **Append-only:** never edit or delete prior rows; supersede a wrong call with a new row.
- Prefer evidence produced by committed scripts over hand-made one-offs (`~/.agents/skills/principle-encode-lessons-in-structure/SKILL.md`).

## Audit the log against the transcript

Before handing back, read THIS run's raw transcript (Antigravity: `~/.gemini/antigravity/brain/<uuid>/.system_generated/logs/transcript.jsonl`; Claude Code: `~/.claude/projects/<slug>/*.jsonl`; Cursor: active workspace `agent-transcripts/` — never glob unrelated projects). Walk every row this run wrote:
- Confirm every row maps to a real decision/action and every evidence pointer resolves to what it claims.
- Add rows for any unlogged fork, pivot, or abandoned approach.
- Supersede (never edit/delete) any inaccurate row with what actually happened.

## Independent review of the trail

Before handing back, spawn a fresh read-only reviewer subagent (prefer another model family when available; disclose the reviewer model name on its own line `reviewed by <model>`). Self-review is not a substitute. The reviewer reads the TSV trail and raw transcript and flags:
- Decisions with weak or absent evidence.
- Verification steps skipped or claimed without proof in the transcript.
- Risky choices in hindsight (premature, scope-creeping, papering over symptoms).
- Gaps a human would miss on a quick skim.

End the reply with an `Attention` section starting with `reviewed by <model>`, followed by specific row/moment flags (or `No flags`).
