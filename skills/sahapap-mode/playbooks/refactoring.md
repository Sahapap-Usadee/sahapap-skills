# Refactoring

1. Pin observable behavior before editing. Reuse existing checks or capture representative inputs and outputs. Add characterization tests only for gaps.
2. Identify what becomes simpler or safer (ownership, invalid states, coupling or control flow). Remove proven dead weight before adding indirection. For broad surveys use `~/.agents/skills/improve-codebase-architecture/SKILL.md`.
3. Move in small steps. Check callers, strings, config, documentation and external consumers before retiring APIs. Preserve required compatibility and unresolved platform constraints. Separate features and unrelated bug fixes.
4. Replay the same inputs after each step. For wide changes compare old and new outputs with an equivalence check. Drop your own speculative edits with no demonstrated benefit.
5. Report the concrete improvement and any gaps in equivalence or [required checks](../SKILL.md#verification-by-risk).
