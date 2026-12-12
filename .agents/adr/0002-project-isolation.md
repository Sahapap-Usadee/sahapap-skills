# 0002 · Keep project rules local

A shared installation follows the user between unrelated repositories.

## Decision

Read the active project's rules first. Keep private ticket names, build steps and approval workflows with their owners.

## Trade-off

Embedding a team workflow in a global skill risks stale commands and disclosure outside that team.

## When to revisit

Promote a rule only when its value survives removal of all project-specific details.

See [Scope](../../SCOPE.md) and [worker instructions](../../skills/sahapap-mode/worker.md).
