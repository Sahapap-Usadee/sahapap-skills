# Coordinate a run

Use this for execution. A [plan](playbooks/multi-phase-plan.md) or a [status request](playbooks/review-and-pr.md) ends at its own deliverable.

## Set the boundary

Name the authorized items, target branch, observable finish line and limits on time, spend or attempts. Local verification, opening a PR, monitoring and merging are distinct milestones. Stop at the requested one. Start open-ended work with a bounded batch. Defer unrelated discoveries.

## Run the queue

1. Keep one host checklist. For each item track its owner, dependencies, write scope, current revision or output, evidence and next action or blocker. Reuse existing branches and PRs only after verifying ownership and intent.
2. Resolve shared contracts and the riskiest unknown first. Give each independently verifiable change one owner through fixes. Count reviewers and descendants against the worker limit. Reserve capacity for verification. Start ready items while others wait, within isolation, CI and review capacity. When reviews back up, finish open work before starting more.
3. Check actual progress on completion events or a bounded wake-up when the host supports it. Inspect stalled descendants through their artifacts and processes. If the host can't wake or persist state, report the last observation and handoff point. Never promise background coverage without a running mechanism.
4. Inspect the integrated result against the original goal. Apply [verification by risk](SKILL.md#verification-by-risk) per item and [delivery gates](playbooks/review-and-pr.md#delivery) for requested PR work. If a common check fails across items, pause affected work and isolate the shared cause. Continue independent items within budget.

## Hold and recovery

On hold, handoff or budget exhaustion stop dispatch and writes. Propagate to all owners. Check active writers and in-flight remote actions, including queued merges, before claiming a safe stop. Report anything still live or uncertain. Preserve drafts. Checkpoint the goal, last verified state, owners, pending actions and next safe step in the checklist or chat. For an authorized durable trail use `~/.agents/skills/show-me-your-work/SKILL.md`.

On authorized resume compare the checkpoint with live ownership, inputs, outputs and remote state. Resolve uncertain external actions before retrying. Never replace a writer until it has exited or lost write access. Refresh stale work and its dependents only.

Report completed items with evidence, pending gates and the next action per blocker. Distinguish opened, ready, queued and confirmed merged PRs. Measure throughput by verified outcomes, including rework and reversions when known. Splitting a change solely to raise the PR count adds review load.
