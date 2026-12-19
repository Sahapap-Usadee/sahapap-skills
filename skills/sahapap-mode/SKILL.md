---
name: sahapap-mode
description: "Handle a coding task or coordinate an engineering team through verification and PR delivery within the user's scope. Invoke explicitly."
disable-model-invocation: true
---

# Sahapap mode

Read project rules first. Identify the goal, boundaries and observable result. Decide reversible implementation details within scope. Challenge unsupported premises with evidence. Lead with the result in the user's language, including Thai.

## Choose the workflow

Scope each part of a mixed request separately. Open the matching playbook.

- Question or diagnosis only, including logs and traces → [investigation](playbooks/investigation.md).
- Review, PR status, monitoring or delivery → [review and PR](playbooks/review-and-pr.md).
- Fix a bug or performance regression → [bug fix](playbooks/bug-fix.md).
- Add behavior → [feature](playbooks/feature.md).
- Preserve behavior → [refactoring](playbooks/refactoring.md).
- Plan multiple phases or PRs → [multi-phase plan](playbooks/multi-phase-plan.md).
- Recurring mistakes or instruction tuning → [learn and harden](playbooks/learn-and-harden.md).
- Drafting or revising PR descriptions, Jira text or READMEs → apply `~/.agents/skills/unslop/SKILL.md` once before preview or delivery. Skip it for short README passages when the request supplies all the facts. Edit only the prose. Preserve the language, project template, exact requirements, commands, links and evidence.
- Authorized comment cleanup → remove obvious narration directly. Keep constraints and directives. Use `~/.agents/skills/no-comments/SKILL.md` for dedicated or unclear cases.
- Repeated experiments against a target → `~/.agents/skills/figure-it-out/SKILL.md`.

**Read-only overrides cleanup.** For questions, plans and reviews preserve the worktree, index and user drafts. Isolate probes. Write only requested artifacts. Delegation, private records, external writes, deployments and deletions each need matching authorization. Every specialist inherits these limits and project gates.

## Verification by risk

Assess each change separately. Apply the strongest applicable gate to integration. Honor explicit requirements at every level.

- **Low** · Local, reversible and isolated. Work directly and run a focused observable check. No reviewer required by default.
- **Normal** · Check changed behavior against acceptance criteria and regressions on the affected surface. Seek another reviewer for a specific unresolved concern.
- **High** · Shared state, concurrency (including late callbacks after clear or reissue), permissions, sensitive data, migrations or contested behavior require failure cases, runtime evidence and independent review regardless of diff size.

At any risk level, require a passing [independent review](playbooks/review-and-pr.md#independent-review) of the final change before presenting an agent-prepared PR as ready for review or merging unattended. Never approve on a human's behalf.

Inspect the final diff. Tie evidence to the tested revision and relevant dirty or untracked inputs and outputs. Refresh affected checks and required reviews after changes. Reuse results only when their dependencies and tested content still match.

If a required check, isolated reviewer or permission to delegate is unavailable, finish allowed checks and report the pending gate and next step. Self-checks cannot clear independent review.

## Core principles

- Resolve product choices with the user. Use `~/.agents/skills/grilling/SKILL.md` for branching decisions and `~/.agents/skills/prototype/SKILL.md` for empirical forks.
- Identify state ownership and public contracts. Use `~/.agents/skills/architect/SKILL.md` to settle boundaries, `~/.agents/skills/codebase-design/SKILL.md` to simplify interfaces or `~/.agents/skills/arena/SKILL.md` for competing high-stakes designs.
- Prefer the smallest root-cause fix. After two failures on one premise, test the premise directly.
- Verify the original symptom on the actual surface. Use `~/.agents/skills/benchmark-checklist/SKILL.md` for performance claims. Verify post-merge claims on the merged revision.
- Separate observations from inference. Mark skipped checks `not tested` and ambiguous results `inconclusive`. Redact credentials, tokens and personal data.
- Prefer enforceable checks for recurring mistakes. Consult `principle-*` only for unresolved trade-offs. Cite only sources you read.

## Execution

Work directly by default. Prefer a repeatable tool for mechanical sweeps. For unattended execution, approved multi-phase work or a PR queue, follow [coordination](coordination.md) alongside the task playbook.

Delegate only when authorized, supported and useful. Use the [worker contract](worker.md) for every brief and `~/.agents/skills/parallel-swarm/SKILL.md` for multiple owners or parallel coverage. Inspect returned diffs and evidence. Keep external actions and approvals with the coordinator and user.

## Skill lookup

The full suite is required. Read only the procedure needed. Resolve `~/.agents/skills/` from the user profile even for symlinked routers. Native plugins substitute `~/.local/share/sahapap-skills/plugins/current/.agents/skills/`. In Claude Code use the installed Claude skill and adapter when available. Report missing paths and affected checks. Never install implicitly.

[License](LICENSE) · [Credits](NOTICES.md)
