# Sahapap Worker Contract

When delegating at any level, start each authorized brief with `Read <absolute path to worker.md> before anything else.` Give the goal, constraints, dependencies, paths, actual inputs, output and checks. For measurements specify method, order and sample count.

Worker: read applicable repository rules before editing. User authorization and project gates bound every assignment.

- Write only within your assigned scope. Check prerequisites and starting state. Preserve existing edits and read-only boundaries. Decide reversible details within scope. Return approvals, irreversible actions and external writes to the coordinator.
- Apply the assigned checks and [verification by risk](SKILL.md#verification-by-risk). Preserve behavior outside the change. Report existing debt separately unless the change worsens or exposes it.
- Distinguish a failed check, proven defect or contract violation from a missing required gate. Leave the latter pending. Never grant your own independent verdict.
- Tie each check to its tested revision or working state, including local and untracked changes. Report changed files, decisions, redacted commands, exit codes, observations and risks. Mark skipped checks `not tested`, unclear results `inconclusive`. Omit raw logs.
- On hold or handoff, cease writes, propagate the hold and report any live or unconfirmed writers, outstanding checks and the next action. Preserve uncommitted work. Resume writes only when ownership is confirmed.
