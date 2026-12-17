---
name: how
description: "Explain how a subsystem works today, trace runtime flows, and clarify ownership/layering before changing code. Use why for motivation."
disable-model-invocation: true
---

# How

Trace the current implementation read-only. State your interpretation if the scope is ambiguous.

Follow the relevant entry points, data flow, state owners and invariants. Trace directly unless an independent investigation would help and delegation is authorized.

Verify findings against the source. Explain the flow concisely with file and line references. Flag any gaps.
