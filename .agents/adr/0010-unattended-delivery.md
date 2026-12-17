# 0010 · Bound unattended delivery

## Decision

Load [coordination](../../skills/sahapap-mode/coordination.md) for approved runs and queues alongside the existing task playbook. Let the host provide isolation, wake-ups and access control. Keep one checklist and stop at the authorized milestone.

Extend [0008](0008-review-gates.md) for unattended merges. A fresh non-author must cover the final change before the coordinator merges without a human present. This does not add a reviewer to routine local work or authorize publication. A host signal about CI alone cannot establish approval or identity of the code that will land.

## Trade-off and revisit

A missing reviewer, conditional merge or protected queue can leave delivery pending. Revisit with [operational cases](../../evals/cases.md#operational-cases) if a stale result survives a change, a retry duplicates a PR or review capacity limits verified throughput.
