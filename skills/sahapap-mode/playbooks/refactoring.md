# Refactoring

1. Pin observable behavior before editing. Run the existing check or capture actual output at a public seam. Add characterization tests only for uncovered contracts.
2. Simplify in small verifiable units. For boundary changes consult `~/.agents/skills/architect/SKILL.md` and `~/.agents/skills/codebase-design/SKILL.md`. For broad architecture surveys use `~/.agents/skills/improve-codebase-architecture/SKILL.md`. Check all affected callers and external contracts before retiring an API.
3. Compare the same inputs and outputs after each unit. Preserve constraints, including platform workarounds. Separate new features and unrelated bugs from this change.
4. Run [review and PR](review-and-pr.md) within the requested scope.

**Done:** matching observable behavior, confirmed callers and simpler ownership or control flow. Explain any missing verification.
