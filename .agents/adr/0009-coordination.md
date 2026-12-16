# 0009 · Coordinate only work that benefits from it

Independent workspaces prevent file collisions but do not resolve incompatible contracts or prove an old writer has stopped.

## Decision

Keep one coordinator. For [parallel work](../../skills/parallel-swarm/SKILL.md) settle shared contracts, assign one writer per isolated slice and release only ready work. A replacement must have exclusive ownership. Check the integrated result. Keep current state in one host checklist and write a durable decision trail only within scope. Propagate a hold to every owner and check for live writers before acknowledging a stop. Reconcile the checkpoint with live state on resume. Consult history only for missing context.

Reserve [figure-it-out](../../skills/figure-it-out/SKILL.md) for iterative experiments with a fixed workload and scoring method, a correctness check and an explicit stopping rule. Keep host commands and release approvals with the project.

## Trade-off and revisit

State reconciliation costs time and a missing ownership signal can block a slice. Keep coupled changes with one owner. Revisit after a lost handoff, duplicate write or stale verdict in the [operational cases](../../evals/cases.md#operational-cases).
