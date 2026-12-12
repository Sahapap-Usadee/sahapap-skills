# 0006 · Preserve unresolved constraints

Formatting can remain correct even when cleanup removes the reason it matters.

## Decision

Keep comment review read-only. Remove an unresolved constraint only when authorized and a verified replacement exists.

## Trade-off

Deleting first and reporting later forces the user to recover knowledge from history.

## When to revisit

Reconsider a specific constraint when the owner resolves it or executable checks enforce it.

See [Billing example](../../evals/fixture/labels.py) and [observed outcome](../../evals/README.md#first-run).
