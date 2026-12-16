---
name: show-me-your-work
description: "Keep one append-only decision trail for long-running work. Link evidence to decisions and audit the trail within authorized scope."
disable-model-invocation: true
---

# Show me your work

In the optional plugin bundle, resolve global skill paths against sibling skills first, then `~/.local/share/sahapap-skills/plugins/current/.agents/skills/`. Pass resolved paths to workers. Report missing dependencies without installing them.

## Record decisions

Use a persistent file only when authorized. Otherwise keep a checkpoint in chat. Maintain current task status in the host checklist. The trail records decisions, pivots, checks, handoffs and blockers, skipping routine actions.

Use one append-only TSV (`decisions.tsv` or an agreed path), uncommitted unless committing that file is specifically authorized. Use a single coordinator to append worker reports. Follow `references/decision-log-template.tsv` with columns `ts`, `phase`, `decision`, `why`, `evidence`, `result`. The evidence cell points to a revision, PR, source line or redacted artifact.

Run `scripts/log.sh <logfile> <phase> <decision> <why> <evidence> <result>` for timestamps, header and single-line, formula-safe cells. On takeover use a `start` row identifying the new run and prior timestamp range. Supersede inaccurate rows with new ones. Never rewrite history.

## Audit within scope

Before handoff, resolve evidence pointers and reconcile this run's decisions with actual outputs. If authorized and available, compare this run's scoped transcript for omissions and unsupported claims. Keep unrelated sessions and sensitive data private. Record gaps and corrections. A file or transcript you could not inspect remains unverified.

For an independent audit, use a fresh read-only reviewer when permitted. Prefer a different family only if allowed to receive the evidence. Supply the trail and only authorized source material. Ask for skipped checks, weak evidence, risky decisions and missing handoffs. Report the reviewer, flags and unverified portions. If required review is unavailable, leave it pending. Logging alone never authorizes reading transcripts, delegation, commits or publication.
