# Multi-phase plan

The plan is the deliverable. For an obvious change give a short plan in chat and stop. Keep production files and drafts untouched.

1. Resolve product decisions with the user and technical uncertainties through isolated probes.
2. Order vertical slices by dependency. Give each a goal, owner role, prerequisites, allowed paths, shared contracts, automated check and real-surface pass condition. Identify independent work and integration points. For performance risks name a workload, baseline, metric and failure threshold.
3. Mark UX changes and irreversible decisions for human review. Include [required verification](../SKILL.md#verification-by-risk) and unproven assumptions.
4. Return the plan in chat or in a requested file. Use `~/.agents/skills/to-tickets/SKILL.md` only for explicitly authorized tracker work. Stop here. Start [execution](../coordination.md) only on explicit approval.
