# Playbook: Multi-phase plan

**The plan is the deliverable; stop and wait for explicit user approval before executing Phase 1.**

1. **Skip ceremony if small.** For a 1–2 file change with an obvious path, return a short plan in chat and stop. Size never authorizes implementation.
2. **Resolve unknowns without touching production files.**
   - Clarify product/scope decisions via `~/.agents/skills/grilling/SKILL.md`.
   - Settle technical/UI forks via `~/.agents/skills/prototype/SKILL.md` inside `/tmp` or a throwaway worktree so the main working tree stays clean.
3. **Write a verifiable slice plan.**
   - Return a compact plan in chat or, when requested, in a file breaking work into vertical tracer-bullet slices with explicit dependency edges and allowed file scopes (use `~/.agents/skills/to-tickets/SKILL.md` only when creating external tracker tickets, keeping file scopes in the plan).
   - Give every slice: goal, dependencies, touched paths, automated check, and live real-surface proof.
   - Mark slices with UX changes or one-way doors as human-review gated.
4. **Hand back and stop.** Return the plan or its path, dependency order, gated items, and unproven assumptions. Start execution only on explicit approval.

**Completion criterion:** zero production edits in the main working tree, every slice independently verifiable, and explicit approval requested before Phase 1.
