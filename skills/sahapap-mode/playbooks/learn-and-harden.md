# Playbook: Learn and harden

**Turn session friction into durable leverage. Fix the repo first, prune prose second, edit skills last.**

1. **Mine the session and recent history.**
   - Inspect the current session (or specified transcript) for corrections, wasted exploration, skipped checks, and noisy instructions.
   - Check recent commits, reverts, or review comments when hunting recurring repo mistakes.
2. **Route each finding by the Correction Pyramid (`~/.agents/skills/principle-encode-lessons-in-structure/SKILL.md`):**
   - **Repo recurring mistake (2+ times)** → read `~/.agents/skills/correct/SKILL.md`: fix at the highest level that holds (Architecture > Types/Lint/CI > Behavior Test > Repo Docs last) and prove the new check catches a real past failure.
   - **Repo agent environment (navigation, checks, tool economy)** → read `~/.agents/skills/retro/SKILL.md`.
   - **Session-mined cross-project skill improvement (holds in 6 months)** → read `~/.agents/skills/reflect/SKILL.md` + `~/.agents/skills/writing-for-agents/SKILL.md`.
   - **Upgrading to a smarter model or auditing a skill/instruction suite (cruft vs load-bearing)** → read `~/.agents/skills/skill-audit/SKILL.md` (propose-only report + hunk-by-hunk diff, followed by applicable Step 6 checks after approval).
   - **Bloated docs / `AGENTS.md` / skills (mechanical enforcement + ablation)** → read `~/.agents/skills/no-prose/SKILL.md`: finish Steps 1–2 first. Section 3 requires an explicitly approved budget and the pilot and quota checks.
   - **Prompt comparisons** → use `~/.agents/skills/benchmark-checklist/SKILL.md` and Step 7 of `~/.agents/skills/claude-api/shared/prompt-audit.md` for attribution. Start with a bounded before/after check. Only run blinded ablation under an explicitly approved budget with the safeguards in `~/.agents/skills/no-prose/SKILL.md`.
3. **Present proposals and wait for approval** using the routed skill's proposal format (e.g., `Accepted` / `Rejected` / `Backlog` for `~/.agents/skills/reflect/SKILL.md`; confidence-ordered Audit Report + hunk-by-hunk diff for `~/.agents/skills/skill-audit/SKILL.md`).
4. **Apply only approved edits.** Match checks to the changed surface. For router changes use the [router validator](../scripts/check-skills.py). For the installed suite, use the installation check in Step 6 of `~/.agents/skills/skill-audit/SKILL.md`. Check edited files directly and follow the routed skill’s applicable checks.

**Completion criterion:** every accepted proposal has evidence, approval before edits and results for the applicable checks. Report pending verification explicitly.
