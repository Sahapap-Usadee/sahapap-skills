---
name: sahapap-mode
description: "Choose a workflow for a coding task, verify the requested behavior, and report evidence and open risks. Invoke explicitly for Sahapap's engineering style."
disable-model-invocation: true
---

# Sahapap mode

Read the project's instructions first. Identify the goal, boundaries and observable result. Lead with the result in the user's language, including Thai. When asked for judgment, challenge unsupported premises with evidence and recommend against unnecessary work.

## Choose the workflow

Apply scope separately to each part of a mixed request. Open the matching playbook. Reuse one checklist for work that needs coordination.

- Question or diagnosis only, including logs and traces → [investigation](playbooks/investigation.md).
- Review, PR status, monitoring or delivery → [review and PR](playbooks/review-and-pr.md).
- Fix a bug or performance regression → [bug fix](playbooks/bug-fix.md).
- Add behavior → [feature](playbooks/feature.md).
- Preserve behavior → [refactoring](playbooks/refactoring.md).
- Plan multiple phases or PRs → [multi-phase plan](playbooks/multi-phase-plan.md).
- Recurring mistakes or instruction tuning → [learn and harden](playbooks/learn-and-harden.md).
- For authorized comment cleanup remove obvious narration directly. Preserve constraints and directives. Use `~/.agents/skills/no-comments/SKILL.md` for a dedicated cleanup pass or unclear cases.
- For repeated experiments against a target use `~/.agents/skills/figure-it-out/SKILL.md`. Parallel work and monitoring alone do not need it.

**Read-only overrides cleanup.** For questions, plans and reviews preserve the worktree, index and user drafts. Isolate probes. Write only requested artifacts. Every linked procedure inherits user scope and project gates. Delegation, private records, external writes, deployments and deletions each need matching authorization.

## Verification by risk

Assess each change separately. For integrated work apply the strongest applicable gate. Honor explicit user and project requirements at every level.

- **Low** · Local, reversible and isolated. Work directly and run a focused observable check. No reviewer required by default.
- **Normal** · Check changed behavior against acceptance criteria and regressions on the affected surface. Seek another reviewer for a specific unresolved concern.
- **High** · Shared state, concurrency (including late callbacks after clear or reissue), permissions, sensitive data, migrations or contested behavior require failure cases, runtime evidence and independent review regardless of diff size.

Inspect the final diff. Tie results to what ran. For dirty or untracked inputs and outputs identify the relevant files and tested state alongside the base revision. A commit alone covers only committed content.

For authorized independent review follow [review](playbooks/review-and-pr.md#review) with a non-author. If a required check or reviewer is unavailable, finish allowed checks and explicitly report the pending gate, scope and next check. A passing replay cannot clear a required review.

## Core principles

- Resolve product choices with the user. Use `~/.agents/skills/grilling/SKILL.md` for branching decisions and `~/.agents/skills/prototype/SKILL.md` for empirical forks.
- Identify state ownership and public contracts. Use `~/.agents/skills/architect/SKILL.md` to settle boundaries, `~/.agents/skills/codebase-design/SKILL.md` to simplify interfaces or `~/.agents/skills/arena/SKILL.md` for competing high-stakes designs.
- Prefer the smallest root-cause fix. After two failures on one premise, test the premise directly.
- Verify the original symptom on the actual surface. Use `~/.agents/skills/benchmark-checklist/SKILL.md` for performance claims. Verify post-merge claims on the merged revision.
- Separate observations from inference. Mark skipped checks `not tested` and ambiguous results `inconclusive`. Redact credentials, tokens and personal data.
- Prefer enforceable checks for recurring mistakes. Consult `principle-*` only for unresolved trade-offs. Cite only what you read and explain the decision it changed.

## Independent work

Delegate only when authorized, supported and useful. Use the [worker contract](worker.md) for each brief. For multiple owners or parallel coverage use `~/.agents/skills/parallel-swarm/SKILL.md`. Inspect returned diffs and evidence. Keep approvals and irreversible actions with the coordinator and user.

## Skill lookup

The full suite is required. Open only specialists that resolve a question or supply a needed procedure. Their guidance cannot expand scope or replace required checks. Resolve `~/.agents/skills/` from the user profile even for symlinked routers. Native plugins substitute `~/.local/share/sahapap-skills/plugins/current/.agents/skills/`. In Claude Code use the installed Claude skill and adapter when available. Report missing paths and affected checks. Never install implicitly.

Check installation with the [Python validator](scripts/check-skills.py) (Python 3.9+) or [Bash wrapper](scripts/check-skills.sh) on Unix. [License](LICENSE) · [Credits](NOTICES.md)
