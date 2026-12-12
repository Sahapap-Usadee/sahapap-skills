# Playbook: Bug fix

**Every shipped line traces to runtime evidence; revert only your own edits from any refuted hypothesis.**

1. **Red repro first.** Produce one fast, deterministic command/test that fails (**red**) on the exact symptom. For hard/unclear bugs or flakes, read `~/.agents/skills/diagnosing-bugs/SKILL.md` (and `~/.agents/skills/why/SKILL.md` for regression history).
2. **Minimise and root-cause.** Strip the repro to load-bearing inputs and falsify hypotheses with runtime evidence (`~/.agents/skills/principle-fix-root-causes/SKILL.md`). After two failed fixes sharing one premise, read `~/.agents/skills/principle-attack-the-premise/SKILL.md`.
3. **Minimal fix.** If crossing module boundaries, read `~/.agents/skills/architect/SKILL.md`. Implement small 1–2 file fixes directly, or, only if authorized and available, delegate wider edits to a fresh subagent (`worker.md` line 1) with the red seam (`~/.agents/skills/tdd/SKILL.md` + `~/.agents/skills/principle-sequence-verifiable-units/SKILL.md`).
4. **Verify on the original surface.** Re-run both the regression test and the un-minimised repro; confirm zero leftover debug probes.
5. **Review within scope.** Run [review and PR](review-and-pr.md) and attach redacted failing-then-passing output.

**Done:** redacted red→green proof on the real surface, zero leftover debug logs, clean independent review, and stated root cause.
