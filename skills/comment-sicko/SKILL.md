---
name: comment-sicko
description: "Audit comments without editing. Identify redundant narration and constraints that need evidence or a tested replacement."
disable-model-invocation: true
---

# Comment review

Read only the named files or scoped diff, including working changes. Leave files, index, comments and suppressions untouched.

- Recommend removal of obvious narration or proven stale text. Give a location and evidence.
- Preserve attribution, public contracts, platform constraints, vendor behavior, dependency quirks, tool directives and issue links that capture intent.
- Trace warnings, temporary workarounds and suppressions. Explain what could break and propose a check or an owner decision. Uncertainty means keep and flag.

Report suggested removals, retained constraints and unresolved risks. The caller owns any authorized changes.
