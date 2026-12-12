---
name: figure-it-out
description: "Design an auditable playbook when no narrower one fits: a large migration, an ambitious multi-part change, or work a human reviews after stepping away. Scales rigor to the task, runs a hypothesis loop, and logs decisions."
disable-model-invocation: true
---

# Figure it out

In the optional plugin bundle, resolve global skill paths against sibling skills first, then `~/.local/share/sahapap-skills/plugins/current/.agents/skills/`. Pass resolved paths to workers. Report missing dependencies without installing them.

When the task matches no narrower playbook, design one. The deliverable before any code is the workflow itself: a sequence of phases that scales rigor to the task, runs the scientific method, and leaves a decision trail a human can audit after stepping away.

## Start

Open a checklist whose first item is to read `## Core principles` in `~/.agents/skills/sahapap-mode/SKILL.md`, then add Phases A–E below.

## Phase A: Frame

Ground first, then commit. Do not start the run until you can state:

- The definition of done as a falsifiable predicate (`~/.agents/skills/principle-prove-it-works/SKILL.md`).
- Scope, quantified: rough units, effort, and blockers grounding surfaced.
- The rigor level, biased high. One-way doors and high blast radius get more; reversible low-stakes steps get less. Rigor is gates and artifacts, not "try harder".

Present the framing and trade-offs before committing to a long run. Reversible work proceeds (`~/.agents/skills/principle-never-block-on-the-human/SKILL.md`), but a multi-hour run earns one checkpoint.

## Phase B: Design the workflow

Decompose into atomic, independently landable units. Sequence riskiest-unknown-first. Scaffold and verification come before features (`~/.agents/skills/principle-foundational-thinking/SKILL.md`).

- Build the verification harness before the work, capturing pre-change baseline so every check reads as `old value vs new value`.
- For one-way-door design decisions, read `~/.agents/skills/architect/SKILL.md` (and `~/.agents/skills/arena/SKILL.md` if contested). Skip it for mechanical work whose shape is already concrete (`~/.agents/skills/principle-laziness-protocol/SKILL.md`).
- Decide what fans out. Parallelize only across seams, giving each code writer its own isolated worktree or branch (`~/.agents/skills/principle-separate-before-serializing-shared-state/SKILL.md`).
- Write the designed phase list down so the human can review it.

Then execute the design, adding its concrete steps to the checklist between Phases C and D, and weave Phase D logging into every landed step.

## Phase C: Run the loop

Each unit is an experiment. State the hypothesis, make the smallest change, measure against the predicate on the real artifact, keep it if it advanced, revert it if it did not (`~/.agents/skills/principle-sequence-verifiable-units/SKILL.md`).

- Verify by inspecting the real artifact, never a self-report. When something passes too easily, suspect the observation method first.
- Pair delegated work with an independent verifier. If a worker games a gate, reset and harden the contract; if the gate itself is wrong, fix the gate in its own change.
- A verdict is `VERIFIED`, `NOT VERIFIED`, or `INCONCLUSIVE`. `INCONCLUSIVE` is never a pass.

## Phase D: Keep the audit trail

Log the run via `~/.agents/skills/show-me-your-work/SKILL.md`. Commit the trail when the work is ambitious enough that a reviewer needs it to trust the PR.

## Phase E: Verify and hand back

Check the whole against the Phase A predicate on the real product, not just the harness. Encode any recurring correction as a gate, lint rule, check, or script (`~/.agents/skills/principle-encode-lessons-in-structure/SKILL.md`).

**Reply:** designed playbook, rigor level and why, decision-trail path, verified predicate results, and open items.
