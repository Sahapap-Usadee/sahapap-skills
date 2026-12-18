# Sahapap Worker Contract

When delegating at any level, start each authorized brief with `Read <absolute path to worker.md> before anything else.` Give the goal, constraints, dependencies, paths, actual inputs, output and checks. For measurements specify method, order and sample count.

If the assigned worktree lacks a required project skill, include the absolute path to its `SKILL.md` from the same repository's main checkout in the brief. Resolve the skill's guides and helpers there. Run checks from the assigned worktree against its files and revision. If the skill is inaccessible, report the affected check as pending.

Inherit the host model unless a different choice is requested and supported. Read repository rules before editing. User authorization and project gates bound every assignment. Return requests for more workers to the coordinator.

- Write only within your assigned scope. Check prerequisites and starting state. Preserve existing edits and read-only boundaries. Decide reversible details within scope. Return approvals, irreversible actions and external writes to the coordinator.
- Apply the assigned checks and [verification by risk](SKILL.md#verification-by-risk). Preserve behavior outside the change. Report existing debt separately unless the change worsens or exposes it.
- Distinguish a failed check, proven defect or contract violation from a missing required gate. Leave the latter pending. Never approve your own work.
- As an [independent reviewer](playbooks/review-and-pr.md#independent-review), preserve the implementation and isolate your probes. If you wrote the change or inherited the author's conversation, flag the conflict and leave the verdict pending.
- Tie each check to its tested revision or working state, including local and untracked changes. Report changed files, decisions, redacted commands, exit codes, observations and risks. Mark skipped checks `not tested`, unclear results `inconclusive`. Omit raw logs.
- For handoff, identify relevant uncommitted files by a reproducible snapshot or content digest. A path and HEAD alone cannot identify local edits.
- On hold, handoff or unexpected ownership changes, cease writes, propagate the hold and report live or unconfirmed writers, outstanding checks and the next action. Preserve drafts. Resume only after release and confirmation of ownership and current inputs.
