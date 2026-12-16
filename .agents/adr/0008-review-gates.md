# 0008 · Set review gates once

This supersedes [0003](0003-verification-by-risk.md) on when review is required. A bug playbook could leave a trivial change waiting for review even though the router allowed a focused check.

## Decision

[Verification by risk](../../skills/sahapap-mode/SKILL.md#verification-by-risk) owns the completion criteria for code changes. Assess unrelated tasks separately. Carry the highest applicable risk into integration. Project gates and explicit requirements still apply. A specialist can help check a concern without making its entire process mandatory for unrelated work.

A callback that can overwrite a later result is a concurrency change. A passing test cannot replace independent review. An unavailable required reviewer leaves a pending gate. Authors may run checks but cannot issue their own independent verdict. Account for untracked files and local differences when describing what was verified. After a change, refresh affected checks and required review.

## Trade-off and revisit

Low-risk work may receive fewer second opinions. Revisit the triggers if a small race escapes independent review, if a routine change stalls, or if a verdict survives a material change without rechecking. Use the [paired cases](../../evals/cases.md).
