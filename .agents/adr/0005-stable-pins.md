# 0005 · Pin Stable dependencies

Upstream projects change independently. A release needs a reproducible input set.

## Decision

Pin Git revisions in the lock and audit a staged snapshot before activation. Contributors can follow live upstream revisions through Latest.

## Trade-off

Following main on every Stable install makes a previous release hard to reproduce.

## When to revisit

Test upstream updates and a rollback before changing pins. Model and host behavior can still vary.

See [Lock](../../upstream.lock.json) and [Stable installer](../../scripts/stable.py).
