---
name: arena
description: "Compare independent solutions to a consequential design or implementation choice with a blinded judge and verify the combined result."
disable-model-invocation: true
---

# Arena

In the optional plugin bundle, resolve global skill paths against sibling skills first, then `~/.local/share/sahapap-skills/plugins/current/.agents/skills/`. Pass resolved paths to workers. Report missing dependencies without installing them.

Use competing attempts only when the design choice justifies the cost and delegation is authorized. If isolation or the required reviewers are unavailable, report the gap. A direct proposal cannot claim an independent comparison.

## Phase A: Frame

Define the artifact and a private rubric. Budget for two or more candidates and a judge. Use fresh contexts on the selected model unless a model comparison and sharing inputs are authorized. Isolate each output per `~/.agents/skills/principle-separate-before-serializing-shared-state/SKILL.md`.

## Phase B: Fan out

Give each candidate the same task, grounding files and constraints, a separate workspace and a request for the artifact and trade-offs. Report dropouts. With fewer than two completed attempts, leave the comparison incomplete.

## Phase C: Independent judge

Give a fresh read-only judge the rubric and anonymized outputs. Score independently before reading its verdict.

## Phase D: Pick a base

Compare each artifact against each criterion. Resolve disagreements from evidence. Favor maintainable invariants and break ties toward the smaller API per `~/.agents/skills/principle-laziness-protocol/SKILL.md`.

## Phase E: Graft

Adopt only compatible improvements with a clear benefit. Keep the result coherent per `~/.agents/skills/principle-redesign-from-first-principles/SKILL.md`. Revisit assumptions when the candidates solve different problems.

## Phase F: Verify

Verify the combined result on the real surface per `~/.agents/skills/principle-prove-it-works/SKILL.md`. Revisit the rubric or implementation if it fails. Report the choice, judge verdict, model diversity, material trade-offs, dropouts and verification evidence.
