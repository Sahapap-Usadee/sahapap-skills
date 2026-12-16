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
- Settle shared contracts first. Record each slice's owner, prerequisites and write scope. Keep coupled writes together. Parallelize only ready slices in isolated workspaces with one writer each. Release dependent work after verifying its prerequisites.
- Inherit the parent model unless a different model or multi-model race is requested and allowed. Name requested race arms and disclose unavailable models or fallbacks.

## Dispatch and monitor

Read `~/.agents/skills/sahapap-mode/worker.md` for the kickoff and evidence contract. Track assignments, inputs, progress, blockers and next actions in one host checklist.

Track progress through artifacts, process state, test output and dependency events. A slow running check or an approval wait alone does not signal a stall. On hold stop dispatch, propagate to descendants and verify process or lease state before acknowledging a stop. Report live or unknown writers as blocked. Preserve drafts and checkpoint the last verified state.

On authorized resume compare live owners, dependencies and outputs with the checkpoint. A resume signal alone cannot transfer ownership. Reuse valid work, refresh stale slices only. Use `~/.agents/skills/recall/SKILL.md` only if context is missing.

For a dropout or stalled slice, preserve outputs and inspect the last verified state. Resume the same owner when moving live state is costly. Before replacing a writer, confirm the previous writer has stopped or lost write access. Otherwise block that slice. Give a fresh owner the current requirements, revision, work so far and next check. Continue independent slices. A missing race arm or required slice never counts as a pass.

## Integrate and report

Inspect every result, diff and evidence pointer against the assigned inputs. Retry missing evidence once in a fresh context when permitted, then record a gap. Apply the declared race rule. Integrate selected changes in dependency order and rerun affected checks on the combined result. Refresh affected verdicts if inputs change.

Return a concise report per slice or arm with owner, status (`PASS`, `ISSUES`, `BLOCKED` or `GAP`), actual inputs, local outputs and evidence. Distinguish untracked results from the base commit. Include proven defects, dropouts, fallbacks and open gates. Claim full coverage only when every required slice and the integrated checks pass.
