---
name: figure-it-out
description: "Run iterative experiments against a fixed target, check correctness and stop when the budget or goal is reached."
disable-model-invocation: true
---

# Figure it out

In the optional plugin bundle, resolve global skill paths against sibling skills first, then `~/.local/share/sahapap-skills/plugins/current/.agents/skills/`. Pass resolved paths to workers. Report missing dependencies without installing them.

Use this loop for repeated experiments. For a single regression follow the relevant playbook in `~/.agents/skills/sahapap-mode/SKILL.md`. For authorized parallel trials let `~/.agents/skills/parallel-swarm/SKILL.md` manage workers and handoffs. Keep one record of experiments. Use `~/.agents/skills/show-me-your-work/SKILL.md` only for an authorized durable trail.

Agree on time or attempt limits and human gates. For planning alone return the plan and stop.

1. Set the metric, direction, target, representative workload and correctness checks. Confirm the harness distinguishes a known slow or poor case from a control. Count work completed and errors. Freeze inputs, method and scoring before comparing changes. If the harness must change, start a new baseline.
2. Test one hypothesis at a time. Alternate comparable baseline and candidate runs. Record samples, median, spread and regression results using `~/.agents/skills/benchmark-checklist/SKILL.md`. Keep a change only for a gain beyond noise with correctness intact. Revert only your own rejected attempt. Record the decision either way.
3. Stop at the target, budget limit or when remaining experiments cost more than their likely benefit. Report uncertain differences as inconclusive. Never relax the target to claim success.

On hold preserve work and record the last verified trial, open checks and next experiment. On authorized resume recheck inputs and method before reusing results. Report the decision and evidence. Label proposed thresholds separately from agreed criteria.
