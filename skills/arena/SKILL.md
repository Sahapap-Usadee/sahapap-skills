---
name: arena
description: "Spawn N parallel isolated candidates on the same task, judge against a rubric, pick a base, graft the strongest parts, and verify. Use when one attempt at a non-trivial design or implementation could lock in the wrong shape."
disable-model-invocation: true
---

# Arena

In the optional plugin bundle, resolve global skill paths against sibling skills first, then `~/.local/share/sahapap-skills/plugins/current/.agents/skills/`. Pass resolved paths to workers. Report missing dependencies without installing them.

Track phases in your checklist before launching: Frame, Fan out, Judge, Pick, Graft, Verify.

## Phase A: Frame

Every candidate receives the exact same prompt, so the prompt is the contract.

1. State the exact artifact each candidate must produce.
2. Derive a rubric with 3–6 concrete, gradeable criteria for success on this task. Candidates see only the task, not the rubric.
3. Choose 2–3 parallel candidates (keep at least two on dropout). Give each candidate its own isolated workspace (git worktree or branch/share workspace where supported; otherwise `/tmp/arena-<slug>/candidate-<n>/`), per `~/.agents/skills/principle-separate-before-serializing-shared-state/SKILL.md`. Prefer distinct model families when the harness supports them; otherwise use the current model with fresh isolated contexts.

## Phase B: Fan out

Spawn all N candidates in parallel, each with the task, pointers to shared grounding files, its isolated output path, and instructions to return the artifact plus a short rationale naming alternatives considered and rejected. If a candidate drops out, proceed with N-1 (minimum 2) and note the dropout.

## Phase C: Independent judge

After all candidates finish, spawn one fresh read-only judge subagent (prefer a different model family if available, otherwise fresh context on the current model). Run the judge concurrently while you independently read and score candidates in Phase D so you do not anchor on its verdict. Pass blinded path labels (`candidate-1`, `candidate-2`, ...) and the rubric. The judge scores each candidate criterion-by-criterion and recommends a base. Disclose in Outputs if the cross-vendor check did not run.

## Phase D: Pick a base

Read every candidate end-to-end before choosing. Score criterion-by-criterion — never on holistic feel — and compare with the judge. Agreement confirms the pick; disagreement signals bias or an ambiguous rubric — read both rationales before deciding. Pick the base a future maintainer can extend most easily without breaking invariants; break ties toward the smaller API (`~/.agents/skills/principle-laziness-protocol/SKILL.md`).

## Phase E: Graft

Inspect losing candidates for 1–2 high-value improvements worth porting into the base (never most of a loser). Fold grafts by hand per `~/.agents/skills/principle-redesign-from-first-principles/SKILL.md` so the result keeps one coherent mental model. Do not paste mechanically. If candidates converge on one shape, ship the consensus without grafting. If they wildly diverge, Phase A was under-specified: re-frame and re-run rather than averaging conflicting designs.

## Phase F: Verify

Verify the synthesized artifact on its real surface per `~/.agents/skills/principle-prove-it-works/SKILL.md`. If verification exposes a defect the arena missed, either Phase A was wrong (re-frame and re-run) or a candidate caught it and you missed the graft (return to Phase E) — never paper over it in place.

## Outputs

Return the synthesized artifact plus a short note naming: chosen base and rationale, judge verdict (and whether cross-vendor ran), grafted ideas by source candidate, rejected ideas, convergence or dropouts, and verification output.
