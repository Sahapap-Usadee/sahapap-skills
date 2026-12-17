---
name: parallel-swarm
description: "Coordinate independent workers or competing attempts. Isolate writes, recover missing work and verify the combined result."
disable-model-invocation: true
---

# Parallel Swarm

In the optional plugin bundle, resolve global skill paths against sibling skills first, then `~/.local/share/sahapap-skills/plugins/current/.agents/skills/`. Pass resolved paths to workers. Report missing dependencies without installing them.

## Frame

Confirm permission and host support for delegation. Otherwise perform allowed work directly and report any missing coverage or independent verdict.

- Define the result and checks. Split coverage into required slices or declare the race selection rule (first pass, rank all or best of) up front. Use `arena` for judged designs and `interrogate` for adversarial checks.
- Settle shared contracts first. Assign one writer per write scope, including shared files. Keep coupled edits together. Run independent work in parallel in isolated workspaces. Start dependent writes and checks only after prerequisite writes finish and their outputs are verified.
- Inherit the parent model unless a different model or multi-model race is requested and allowed. Name requested race arms and disclose unavailable models or fallbacks.

## Dispatch and monitor

Read `~/.agents/skills/sahapap-mode/worker.md` for the kickoff and evidence contract. Reuse one host checklist for owners, paths, dependencies, outputs, status and blockers. Fill available slots with ready work only. Keep shared integration under one owner.

Check artifacts, tests and descendant processes when a worker goes quiet. A missed update, slow check or approval wait alone does not prove a stall. On hold stop dispatch and writes, propagate to descendants and verify process or lease state before acknowledging a stop. Report live or unknown writers as blocked. Preserve drafts and checkpoint the last verified state.

On authorized resume compare live owners, dependencies and outputs with the checkpoint. A resume signal alone cannot transfer ownership. Reuse valid work, refresh stale slices only. Use `~/.agents/skills/recall/SKILL.md` only if context is missing.

On dropout or stall preserve outputs. Prefer the same owner for costly live state. Replace only after confirmed exit or loss of write access. Otherwise block that slice and continue independent work. Brief the next owner on current inputs, progress and the next check. Missing arms or slices never pass.

## Integrate and report

Match results to the actual inputs and outputs checked. A pre-write pass is a baseline. Verify local content against the handoff snapshot or digest. If uncertain, rerun the affected check. Retry missing evidence once when permitted, then record a gap. Integrate in dependency order under the declared race rule. Verify the combined result and refresh affected verdicts, including consumers of changed shared files.

Return a concise report per slice or arm with owner, status (`PASS`, `ISSUES`, `BLOCKED` or `GAP`), actual inputs, local outputs and evidence. Distinguish untracked results from the base commit. Include proven defects, dropouts, fallbacks and open gates. Claim full coverage only when every required slice and the integrated checks pass.
