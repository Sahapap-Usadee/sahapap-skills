# Playbook: Feature

**You own alignment, shape, review, and proof. Keep Author/Verifier separation: implement small 1–2 file slices directly and arrange independent review when available, or, when authorized, delegate separable/wider implementation slices to a fresh worker.**

1. **Align on scope and done check.** For unclear requirements or UX trade-offs, read `~/.agents/skills/grilling/SKILL.md` until open branches resolve. For empirical forks, read `~/.agents/skills/prototype/SKILL.md` (run in `/tmp` or a throwaway worktree).
2. **Trace and settle the shape.** Read the affected subsystem (use `~/.agents/skills/how/SKILL.md` for large unfamiliar areas). Name the data shape, state owner, and public seams first (read `~/.agents/skills/principle-model-the-domain/SKILL.md` for stateful/branching logic). Across module boundaries, read `~/.agents/skills/architect/SKILL.md` and `~/.agents/skills/codebase-design/SKILL.md`. For contested high-stakes shapes, read `~/.agents/skills/arena/SKILL.md`.
3. **Implement in verifiable slices.** Confirm public seams first. When delegation is allowed and available, give wide or separable slices to a fresh subagent with `worker.md` as line 1, explicit paths, state owner, seams, and checks; for tight edits with a clear seam, implement directly and follow the router's independent review and fallback rules. Follow `~/.agents/skills/tdd/SKILL.md` with the confirmed seams where a cheap local test path exists.
4. **Verify on the real surface.** Read `~/.agents/skills/principle-prove-it-works/SKILL.md` (and `~/.agents/skills/benchmark-checklist/SKILL.md` for performance claims). Run the real app/CLI/API check (or project `verify-*` skill) and capture actual output. Inconclusive or wrong-surface is never a pass; flag it.
5. **Review and clean.** Run [review and PR](review-and-pr.md).

**Completion criterion:** real-surface proof captured, clean review verdict, and the requested deliverable ready (or exact blockers reported).
