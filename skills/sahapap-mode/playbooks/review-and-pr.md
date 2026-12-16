# Review and PR

**Review only** runs the review below and stops. Preserve files, drafts and index. Isolate reproductions. Never clean up, fix or publish during review.

**PR status** reads the current state once and stops. For monitoring, follow only [monitoring](#monitoring). Local changes skip delivery unless requested.

## Review

Follow the team's procedure and [verification by risk](../SKILL.md#verification-by-risk). Check the original request against the exact base and head or working diff, including relevant untracked files. Distinguish proven defects and contract violations from open risks and pre-existing debt.

A fresh reviewer assessing someone else's diff can give an independent verdict directly. When another reviewer is needed, use a fresh non-author with the request, constraints and final diff. Withhold the author's verdict. Choose coverage for the remaining risk. Use `~/.agents/skills/code-review/SKILL.md` for parallel spec and standards reviews, `~/.agents/skills/interrogate/SKILL.md` for disputed failure paths or `~/.agents/skills/blast-radius/SKILL.md` for uncertain downstream impact. Avoid duplicate panels. For unresolved disagreement, prefer a different model family if supported and authorized to receive the data.

## Fixes and delivery within scope

- Fix verified findings in scope. Escalate after three unsuccessful cycles.
- Tie checks and verdicts to the revision or diff examined. After edits, refresh affected checks and required review on the final diff. Reassess dependencies when the base moves. Require CI for the current head where applicable.
- For requested PR preparation, follow the repository template or `~/.agents/skills/pr/SKILL.md` with redacted evidence. Commit, push, post, update or merge only within the grant and after required approvals.
- Report the verdict, evidence, pending gates and publication status. Confirm actual merge and target branch before reporting a merge.

## Monitoring

Use one watcher per job. Re-read the current head and base after events. Ignore late results for older heads. Confirm required checks, artifacts, approvals and applicable review verdicts still cover the current change before reporting readiness. Stop at the requested milestone. If the feed ends earlier, report missing gates and the last verified head. Monitoring alone grants no write or merge authority.
