---
name: how
description: "Explain how a subsystem works today, trace runtime flows, and clarify ownership/layering before changing code. Use why for motivation."
disable-model-invocation: true
---

# How

Explore the codebase to answer "how does X work?" questions. Read-only; make zero edits.

If the scope is ambiguous, state your interpretation and explore so the user can redirect.

## 1. Explore and explain

Spawn one fresh read-only subagent (or trace directly if the target is 1–3 known files) with the user's question and this brief:

> You are writing an architectural explanation for a senior engineer. Explore the codebase read-only and explain how this subsystem works today: entry points, data flow, state ownership, key files/symbols (`path:line`), and invariants. Cite only files and symbols you actually read.

## 2. Present

Present the explanation concisely with verified file links. Light edits for conversation context are fine; do not substantially rewrite the subagent's explanation.
