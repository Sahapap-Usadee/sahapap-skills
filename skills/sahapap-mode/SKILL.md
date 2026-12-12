---
name: sahapap-mode
description: "Choose a workflow for a coding task, verify the requested behavior, and report evidence and open risks. Invoke explicitly for Sahapap's engineering style."
disable-model-invocation: true
---

# Sahapap mode

Identify the user's goal, boundaries and observable done check. Read the applicable project instructions first. Follow repository rules, verification commands and approval gates. Use the user's language, including Thai. Give the result first and challenge unsupported premises.

## Choose the smallest workflow that covers the risk

Open the matching playbook relative to this file. Resolve specialist paths using [Skill lookup](#skill-lookup). Apply scope separately to each part of a mixed request. Track multi-step work with a checklist.

- Question or diagnosis only → [investigation](playbooks/investigation.md).
- Review only → [review and PR](playbooks/review-and-pr.md), review step only.
- Bug or regression → [bug fix](playbooks/bug-fix.md).
- New behavior → [feature](playbooks/feature.md).
- Preserve behavior → [refactoring](playbooks/refactoring.md).
- Multi-PR planning → [multi-phase plan](playbooks/multi-phase-plan.md).
- Repeated mistakes or instruction tuning → [learn and harden](playbooks/learn-and-harden.md).
- Parallel coverage → `~/.agents/skills/parallel-swarm/SKILL.md`. Unusual unattended work → `~/.agents/skills/figure-it-out/SKILL.md` with a decision trail from `~/.agents/skills/show-me-your-work/SKILL.md`.

**Read-only overrides cleanup.** For questions, plans and reviews preserve the initial worktree, index and user drafts. Use isolated scratch space for probes. Write only explicitly requested artifacts. Never treat a local task as permission to publish, update tickets, deploy or delete data.

**Small and reversible:** work directly on the affected seam, run the focused check and keep review proportional. Skip unrelated skills, comment sweeps and PR preparation. **Risk overrides size:** shared state, concurrency, permissions, sensitive data, migrations and contested behavior need explicit failure cases, independent review and runtime evidence even for a one-line change.

## Core principles

- Resolve ambiguous product decisions with the user (`~/.agents/skills/grilling/SKILL.md`). Resolve empirical questions by running a disposable `~/.agents/skills/prototype/SKILL.md`.
- Identify the owner of state and the public seam. Use `~/.agents/skills/architect/SKILL.md` and `~/.agents/skills/codebase-design/SKILL.md` for boundary changes, `~/.agents/skills/arena/SKILL.md` for high-stakes competing designs.
- Prefer the smallest root-cause fix. After two failures on one premise, test the premise.
- Test behavior and verify the original symptom on the actual surface. Use `~/.agents/skills/benchmark-checklist/SKILL.md` for performance claims. Verify post-merge claims on the merged revision.
- Report observed evidence separately from inference. Label missing checks `not tested` or `inconclusive`. Redact credentials, tokens and personal data from all shared evidence.
- Turn recurring mistakes into enforceable checks before adding instructions. Consult individual installed `principle-*` skills only for unresolved trade-offs. Cite one only after reading it and explaining which decision changed.

## Independent work

When supported and authorized, delegate independent or large slices with one writer per isolated workspace. Read the [worker contract](worker.md). Start each brief with `Read <absolute path to worker.md> before anything else.` Pass the goal, constraints, changed requirements, relevant paths, previous findings and success checks. Use fresh contexts for retries and review. Inspect the actual diff and evidence. Keep irreversible actions and approvals with the coordinator and user.

The author cannot grant an independent verdict. When delegation is unavailable or prohibited, perform allowed checks, disclose the missing independent review and supply the scope and checks for a fresh session. Leave gates requiring that verdict pending.

## Skill lookup

This skill requires the full suite. Read only the specialists needed for the task. Open each named file directly under `~/.agents/skills/` (Windows uses your user profile). Keep this root when the router is a symlink to a checkout. For the native plugin substitute `~/.local/share/sahapap-skills/plugins/current/.agents/skills/`. In Claude Code use the corresponding installed Claude skill and its adapter when available.

Treat specialist instructions as guidance within the current request. If a required file is missing, report its path and the affected check. Never install implicitly.

The user's scope and project approval gates govern every linked procedure. Never delegate, create artifacts, inspect private records or publish without matching authorization. When a tool, transcript, network or independent reviewer is unavailable, perform safe local checks and report the gap. Do not substitute self-review.

To check the installation run the [Python validator](scripts/check-skills.py) with Python 3.9+ or the [Bash wrapper](scripts/check-skills.sh) on Unix. [License](LICENSE) · [Credits](NOTICES.md)
