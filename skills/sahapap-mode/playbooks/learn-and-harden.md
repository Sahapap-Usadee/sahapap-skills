# Playbook: Learn and harden

**Turn session friction into durable leverage. Fix the repo first, prune prose second, edit skills last.**

1. **Mine the session and recent history.**
   - Inspect the current session (or specified transcript) for corrections, wasted exploration, skipped checks, and noisy instructions.
   - Check recent commits, reverts, or review comments when hunting recurring repo mistakes.
2. **Route each finding by the Correction Pyramid (`~/.agents/skills/principle-encode-lessons-in-structure/SKILL.md`):**
   - **Repo recurring mistake (2+ times)** → read `~/.agents/skills/correct/SKILL.md`: fix at the highest level that holds (Architecture > Types/Lint/CI > Behavior Test > Repo Docs last) and prove the new check catches a real past failure.
   - **Repo agent environment (navigation, checks, tool economy)** → read `~/.agents/skills/retro/SKILL.md`.
   - **Session-mined cross-project skill improvement (holds in 6 months)** → read `~/.agents/skills/reflect/SKILL.md` + `~/.agents/skills/writing-for-agents/SKILL.md`.
   - **Upgrading to a smarter model or auditing a skill/instruction suite (cruft vs load-bearing)** → read `~/.agents/skills/skill-audit/SKILL.md` (propose-only report + hunk-by-hunk diff, followed by behavioral probe + independent review after approval).
   - **Bloated docs / `AGENTS.md` / skills (mechanical enforcement + ablation)** → read `~/.agents/skills/no-prose/SKILL.md`: always finish Steps 1–2 (enforce-first + delete restatements) before paying for Section 3 blinded ablation, and gate ablation on Wave-1 pilot + quota budget.
   - **Before/after prompt or skill A/B ablation** → run `~/.agents/skills/no-prose/SKILL.md` (Section 3 and its bundled transcript auditor) + `~/.agents/skills/benchmark-checklist/SKILL.md` (and `~/.agents/skills/claude-api/shared/prompt-audit.md` — use the attribution procedure — for prompt-change attribution).
3. **Present proposals and wait for approval** using the routed skill's proposal format (e.g., `Accepted` / `Rejected` / `Backlog` for `~/.agents/skills/reflect/SKILL.md`; confidence-ordered Audit Report + hunk-by-hunk diff for `~/.agents/skills/skill-audit/SKILL.md`).
4. **Apply only approved edits**, run [local validation](../scripts/check-skills.py) with Python 3.9+ on the candidate bundle (zero broken links, leaks, or frontmatter errors), and complete any post-apply verification required by the routed skill (e.g., `~/.agents/skills/skill-audit/SKILL.md` Step 6 behavioral probe + independent review).

**Completion criterion:** every accepted proposal backed by observed evidence, ranked highest-leverage first, applied only after explicit user approval, and verified by the local checker plus the routed skill's post-apply checks.
