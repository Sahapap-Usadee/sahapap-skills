---
name: parallel-swarm
description: "Fan out N parallel workers for slices, races, or gauntlets, drain and verify results, and return one consolidated report."
disable-model-invocation: true
---

# Parallel Swarm

In the optional plugin bundle, resolve global skill paths against sibling skills first, then `~/.local/share/sahapap-skills/plugins/current/.agents/skills/`. Pass resolved paths to workers. Report missing dependencies without installing them.

Harness-agnostic parallel fan-out for coverage sweeps, races, gauntlets, and wide exploration (fallback whenever a harness lacks native `/swarm`, or for lightweight parallel fan-out without opening a swarm board; use `arena` for judged design synthesis and `interrogate` for adversarial break-testing).

## Start

Open a checklist with one entry per phase before launching anything:
1. Frame
2. Fan out
3. Aggregate
4. Report

## Phase A: Frame

1. **State the done predicate** and the exact artifact or report the swarm must return.
2. **Choose the shape:** partition into independent slices, race N workers on identical briefs, or mix both. For a race or mixed shape, declare the selection rule (`first pass`, `rank all`, or `best-of`) before spawning.
3. **Select worker models:** default to inheriting the parent model unless the user requests another model or a multi-model race. For a model race, name each arm's model up front using models available on the current harness; if a requested model is rejected, fall back to the default or closest valid family model and disclose it.
4. **Isolate writers and pin verification inputs:** give every writing worker its own isolated writable workspace (git worktree, `branch`/`share` workspace, or `/tmp/parallel-swarm-<slug>/worker-<n>/` — one writer per worktree/branch per `~/.agents/skills/principle-separate-before-serializing-shared-state/SKILL.md`). When workers verify or measure commits, each brief names the exact commit SHAs; a measurement brief also names the method (sample count, what one sample is, order), and workers must record both in their result.

## Phase B: Fan out

1. **Spawn all N workers in parallel in one turn** using the harness's native parallel/background subagent mechanism (reserve Antigravity native `/swarm` only when the user explicitly invokes `/swarm`).
2. **Kickoff contract:** start every worker kickoff with `Read ~/.agents/skills/sahapap-mode/worker.md before anything else.`. Every brief stands alone: goal, scope, exact slice or race arm, isolated output path (when writing), verification command/method + exact SHAs (when verifying/measuring), and report format (`PASS`, `ISSUES`, or `BLOCKED` with real evidence). A worker that can prove a defect reports `ISSUES` and lists every defect it can prove, not only the first.
3. **Handle dropouts:** if a worker drops out, proceed with `N - 1` and record the dropout (never treat a dropout as a pass).

## Phase C: Aggregate

1. **Inspect every terminal result** (and inspect diffs for writing workers).
2. **Enforce evidence bar:** drop any result that omits the exact SHAs or measurement method named in its brief, and respawn that worker **once** in a fresh context. After a second miss, record a `GAP` — a gap never counts as `PASS`.
3. **Apply shape rules:** for coverage sweeps, every required slice needs a verified result; for races, apply the selection rule declared in Phase A (`first pass`, `rank all`, or `best-of`). Never paste raw worker dumps into the final report.

## Phase D: Report

Return one consolidated in-chat report containing:
- **Framing:** done predicate, shape, and declared race rule (when used).
- **Result table:** `worker / slice`, `status` (`PASS` / `ISSUES` / `BLOCKED` / `GAP`), and concise verified evidence / SHA.
- **Proven issues:** deduplicated one-liners citing exact paths, commands, or repros.
- **Gaps or dropouts:** any missing slice, dropped worker, or model fallback.

**Completion criterion:** every required slice or race arm accounted for with verified evidence (or explicitly reported as `GAP`/dropout), declared race rule applied without raw worker dumps, and zero unmanaged edits outside isolated worker workspaces.
