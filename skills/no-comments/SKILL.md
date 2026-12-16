---
name: no-comments
description: "Review scoped comments and safely remove redundant narration only when cleanup is authorized."
disable-model-invocation: true
---

# No comments

In the optional plugin bundle, resolve global skill paths against sibling skills first, then `~/.local/share/sahapap-skills/plugins/current/.agents/skills/`. Pass resolved paths to workers. Report missing dependencies without installing them.

1. Identify the authorized diff and record existing edits. For review only, report suggestions and stop before any edit. A request to clean comments grants no permission to change logic or publish.
2. Inspect obvious narration directly. For uncertain constraints consult `~/.agents/skills/comment-sicko/SKILL.md`. When independent review is required, use an authorized fresh non-author or report the pending gate. Routine cleanup alone needs no extra reviewer.
3. Remove only proven obsolete or redundant comments in scope. Keep legal notices, public contracts, external workarounds, tool directives and unresolved constraints. Investigate warnings and suppressions before proposing changes.
4. For constraints, propose the smallest enforceable replacement. Preserve the original when permission is absent or declined, the evidence is unclear, or the replacement is unverified. Remove it only after approval and proof that the replacement catches the violation and passes on valid behavior.
5. Inspect the final diff, run relevant checks and report retained risks, deletions and unverified items.
