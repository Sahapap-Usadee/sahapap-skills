# Learn and harden

Collect authorized evidence once. Route each distinct failure to the narrowest owner below. Reuse findings across specialists. Skip changes for one-offs, existing safeguards that worked or insufficient evidence.

- **Repeated repo mistake** → `~/.agents/skills/correct/SKILL.md`. Prefer architecture, then types/lint/CI, behavior tests and finally docs. Show the check catching a past failure.
- **Repo navigation or tools** → `~/.agents/skills/retro/SKILL.md`.
- **Durable cross-project lesson** → `~/.agents/skills/reflect/SKILL.md` and `~/.agents/skills/writing-for-agents/SKILL.md`.
- **Instruction or model upgrade audit** → `~/.agents/skills/skill-audit/SKILL.md`. Propose findings and individual hunks before editing.
- **Excess prose** → `~/.agents/skills/no-prose/SKILL.md`. Inventory rules and enforce mechanical ones first. Keep operational safeguards.
- **Prompt comparison** → compare one change on a known failure and a nearby case that should stay unaffected. Hold host, model, effort, tools and permissions fixed. Count retries and workers per completed task. For attribution use `~/.agents/skills/benchmark-checklist/SKILL.md` and `~/.agents/skills/claude-api/shared/prompt-audit.md`. Blinded ablation requires explicit budget approval, isolation, pilot and quota checks under the no-prose procedure.

Present evidence and proposals in the selected specialist's format. Wait for approval before applying proposals. Verify approved edits on the changed surface using the [router validator](../scripts/check-skills.py) for routing and the skill audit's installation checks for an installed suite. Report outstanding checks.
