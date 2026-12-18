# Project vocabulary

A **mode** is the entry point that picks a workflow. [sahapap-mode](skills/sahapap-mode/SKILL.md)
is itself a **skill**, a directory with a SKILL.md that an agent can read or invoke.
A **playbook** orders the steps for one kind of task. A **principle** helps decide a
trade-off within a step.

| Term | Meaning here |
| --- | --- |
| Owned skill | Maintained under this repository's skills directory and listed in the [install manifest](skills/update-agent-skills/scripts/owned-skills.txt). |
| Upstream skill | Maintained by another project. The [lock](upstream.lock.json) records reviewed sources and full bundle pins. |
| Host or harness | The program running the agent, such as Codex, Claude Code or Grok Build (formerly Cursor). |
| Plugin | A package the host registers. Its external skills live in a separate dependency cache. |
| Stable | The verified release branch used by the full installer. |
| Latest | The contributor workflow that follows a checkout and live upstream revisions. GitHub's “Latest” badge instead points to a published release. |
| Real-surface proof | Evidence from the surface where the user saw the problem, such as replaying the failing search in the app. |
| Independent review | A [fresh non-author's assessment](skills/sahapap-mode/playbooks/review-and-pr.md#independent-review) of the final change against the request, using independently checked evidence. |

A successful install shows that the files and links work. Discovery means the host can
find the skill. A [behavior check](evals/README.md) asks what the agent actually does.
