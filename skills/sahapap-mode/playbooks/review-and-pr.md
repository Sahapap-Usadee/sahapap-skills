# Review and PR

**Review only:** run step 2 alone. Preserve the original files and index, including pre-existing edits. Report findings and verification gaps. Never run mutating cleanup on a review request.

1. **Prepare only authorized edits.** Inspect the scoped diff. Use `~/.agents/skills/no-comments/SKILL.md` for requested comment cleanup. Preserve unresolved constraints and avoid unrelated churn.
2. **Review the exact change.** Follow the team's procedure first. For a small low-risk change one independent reviewer suffices. Otherwise use `~/.agents/skills/code-review/SKILL.md` for spec and standards. For high-risk or contested changes add `~/.agents/skills/interrogate/SKILL.md` with isolated reproductions. Use `~/.agents/skills/blast-radius/SKILL.md` when downstream impact is unclear. Give reviewers the original request and diff, not the author's verdict. Separate verified defects from uncertain risks. If independent review is unavailable, report the gap without claiming a pass.
3. **Fix and recheck when authorized.** Address verified findings in scope, repeat affected checks after the last edit and refresh review on the final diff. Escalate after three unsuccessful cycles.
4. **Publish only on request.** Respect repo approval gates. Prepare commits only within authorization. Use the repository PR template or `~/.agents/skills/pr/SKILL.md` with redacted before/after evidence. Pause at required human gates before any remote write.

**Done:** report the verdict, evidence, unresolved issues and publication status when relevant.
