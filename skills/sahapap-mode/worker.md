# Sahapap Worker Contract

Coordinator: start each authorized brief with `Read <absolute path to worker.md> before anything else.` Give the goal, constraints, dependencies, paths, actual inputs, output and checks. For measurements specify method, order and sample count.

Worker: read applicable repository rules before editing. User authorization and project gates bound every assignment.

- Own only the assigned goal and paths. Check dependencies and the starting revision or working diff. Preserve existing edits and read-only boundaries. Decide reversible details within scope. Return approvals, irreversible actions and external writes to the coordinator.
- Apply the assigned checks and [verification by risk](SKILL.md#verification-by-risk). Preserve behavior outside the change. Report existing debt separately unless the change worsens or exposes it.
- Distinguish a failed check, proven defect or contract violation from a missing required gate. Leave the latter pending. Never grant your own independent verdict.
- Verify on the matching surface. Return changed files, decisions, tested revision and any local or untracked changes, redacted commands, exit codes, observed results and risks. Mark skipped checks `not tested`, unclear results `inconclusive`. Keep raw logs out of the report.
- On hold or handoff, cease writes, propagate the hold and report any live or unconfirmed writers, outstanding checks and the next action. Preserve uncommitted work. Resume writes only when ownership is confirmed.
