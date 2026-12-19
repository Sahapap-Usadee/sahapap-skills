# [![sahapap-mode](docs/sahapap-mode.svg)](skills/sahapap-mode/SKILL.md)

[![Release](https://img.shields.io/github/v/release/Sahapap-Usadee/sahapap-skills)](https://github.com/Sahapap-Usadee/sahapap-skills/releases/latest) [![Verify skills](https://github.com/Sahapap-Usadee/sahapap-skills/actions/workflows/check.yml/badge.svg)](https://github.com/Sahapap-Usadee/sahapap-skills/actions/workflows/check.yml) [Changelog](CHANGELOG.md)

**What if the tests pass and users still see the wrong results?**

[**sahapap-mode**](skills/sahapap-mode/SKILL.md) picks a workflow from your request, checks the behavior you care about and tells you what still needs proof.

```text
/sahapap-mode
When I type "cats" quickly, I sometimes
see results for "cat". Fix it locally.
Don't commit or push.
```

**The case you didn't have to ask for** · Try `cat → cats → cat`. A fix that compares only the search text lets the first “cat” response overwrite the last one. Both match the text, but only one belongs to the latest request.

The [bug-fix playbook](skills/sahapap-mode/playbooks/bug-fix.md) calls for that extra case. Expect a before-and-after replay, a note on whether the app itself was tested and an independent review or a clear **review pending**.

[Install](#install) · [Lead a batch](#lead-a-batch-of-changes) · [PR and Jira examples](#use-it-in-your-project) · [Try it here](#try-it-here) · [Browse the skills](#browse-the-skills)

## Install

**One command installs [76 skills](#browse-the-skills) for your account.** Start with `sahapap-mode` or call a specialist directly.

```sh
npx --yes github:Sahapap-Usadee/sahapap-skills#stable
```

Requires Git, Node.js 22.20+ and Python 3.9+ on macOS or Linux. Windows needs Python 3.12+ and local NTFS. Open `~/.agents/skills/` or paste `%USERPROFILE%\.agents\skills` in Explorer. Restart your agent and try this in a project.

```text
/sahapap-mode How do I run one test here?
Cite the source. Don't change files.
```

Use `/sahapap-mode` in Claude Code or `$sahapap-mode` in Codex. For [Grok Build desktop (formerly Cursor)](https://grok.com/news/cursor-is-now-grok-build), the installer links `sahapap-mode` and `update-agent-skills` into `~/.cursor/skills/`.

Repeat the install command to update. Add `--dry-run` to preview.

[Update or remove](INSTALL.md#full-bundle) · [Troubleshooting](INSTALL.md#troubleshooting-and-updates) · [Plugins](INSTALL.md#native-plugins)

## Use it in your project

Replace the PR number or Jira key with yours. Your agent needs access to the source. If it can't read the PR or ticket, paste the diff and requirements or the ticket text. The replies below are illustrative.

When you ask for a PR description, Jira text or README, `sahapap-mode` uses `unslop` once before showing the draft. It skips that step for a short README passage when you supply all the facts. In both cases it preserves your language, template, requirements, commands, links and evidence.

### Review a teammate's PR

```text
/sahapap-mode Review PR #42.
It should prevent duplicate orders.
Keep the review in this chat.
```

> **Blocking** · In `checkout.ts:48`, the button locks after payment validation returns. Two clicks during validation can each reach `submitOrder`. I reproduced two POSTs with a delayed validator. Whether the server creates two orders is still unverified.

The [review playbook](skills/sahapap-mode/playbooks/review-and-pr.md#review) checks the exact diff against the request and keeps your files and drafts intact.

### Lead a batch of changes

```text
/sahapap-mode Implement the three approved
fixes in the plan. Open a draft PR against
main for each verified fix.
Use up to two local workers at a time,
including reviewers. You may commit and
push your own branches. Stop after one hour.
Don't merge or update the tracker.
```

> **Two drafts opened, one fix blocked.** The search and export fixes passed their checks. The previous writer still has access to the shared index, so I held the import fix. Resume after confirming that writer has stopped or lost access.

The [coordinator](skills/sahapap-mode/coordination.md) keeps independent work moving within the limits you set. Delegation, isolation and background monitoring depend on your host. Opening a draft ends this example. You can also ask for a [readiness check](skills/sahapap-mode/playbooks/review-and-pr.md#readiness) without granting merge permission.

To take a draft further, ask “Use a fresh reviewer to check the export fix. Mark the draft ready for review if it passes. Don't merge.” The [reviewer](skills/sahapap-mode/playbooks/review-and-pr.md#independent-review) checks the final change without inheriting the author's chat. If the host can't isolate the reviewer, the draft stays open with review pending.

If a project skill exists only in the main checkout, the [worker brief](skills/sahapap-mode/worker.md) points to it there. Workers run checks against their own worktrees and report any check they can't run as pending.

### Check your own changes before opening a PR

```text
/sahapap-mode Review my local changes.
"Clear filters" should keep the search
text and fetch results once. Review only.
```

> **One regression** · Clearing filters keeps “boots” in the search box, but both the reset handler and the filter listener trigger a fetch. The existing test only checks the text. Add a request-count assertion to catch the second fetch.

### Take a Jira bug from report to local fix

```text
/sahapap-mode Investigate SHOP-123.
Why does a removed item come back
after refresh? Stop before editing.
```

> **Two possible causes** · The UI hides the item immediately. The ticket screenshot can't tell us whether the delete failed or the refresh returned stale data. Check the delete response and the next cart read for the same item.

If the ticket says a failed removal must keep the item visible and show an error, continue in the same chat.

```text
/sahapap-mode Reproduce SHOP-123 and fix
it locally. Check the ticket's acceptance
criteria. Don't commit, push or
update Jira.
```

> **Local replay** · With a rejected delete, the cart used to show success until refresh. It now keeps the item visible and shows an error. The regression test failed before the fix and passed afterward. Successful removal still survives refresh. Device check pending.

If the agent can't reproduce the failure, the [investigation](skills/sahapap-mode/playbooks/investigation.md#diagnosis) ends with the missing evidence and the next check.

## Try it here

For this developer installer example, open a clone of this repository in a new agent session. For global installs, select `sahapap-mode` in your agent's skill picker, then paste the question below.

```text
Read scripts/install.sh. Will my edits to
an installed skill survive a reinstall?
Compare copy and symlink modes. Cite the
lines that decide the answer. Don't run
the installer or change any files.
```

**Check the answer yourself.** In [the copy branch](scripts/install.sh#L135-L140), the installer replaces the installed copy with files from the checkout. In [the symlink branch](scripts/install.sh#L145-L147), editing through the link changes the checkout itself. Reinstalling from that same checkout keeps the edit.

## Browse the skills

| Source | Included | Try it |
| --- | ---: | --- |
| [Sahapap](skills/sahapap-mode/SKILL.md) | 14 | `/how Trace sign-in from button to API.` |
| [Matt Pocock](https://github.com/mattpocock/skills) | 15 | `/tdd Reproduce a stale search response first.` |
| [Lauren Tan · pstack](https://github.com/cursor/plugins/tree/main/pstack) | 46 | `/architect Sketch two ways to own search state.` |
| [Anthropic](https://github.com/anthropics/skills/tree/main/skills/claude-api) | 1 | `/claude-api Review this Claude API request.` |

The full install links playbook decisions to the installed specialists. For example, [bug fix](skills/sahapap-mode/playbooks/bug-fix.md) calls on `diagnosing-bugs` when a direct check cannot isolate a hard or intermittent failure. The installer preserves the router and all seven playbooks exactly as written here. Your agent controls which commands appear in its picker.

### Choose a playbook

| I want to… | Playbook |
| --- | --- |
| Trace how a feature works | [Investigation](skills/sahapap-mode/playbooks/investigation.md) |
| Reproduce a failure and prevent it from coming back | [Bug fix](skills/sahapap-mode/playbooks/bug-fix.md) |
| Add behavior in small, testable steps | [Feature](skills/sahapap-mode/playbooks/feature.md) |
| Change the structure while preserving behavior | [Refactoring](skills/sahapap-mode/playbooks/refactoring.md) |
| Review a diff, monitor checks or deliver a PR stack | [Review and PR](skills/sahapap-mode/playbooks/review-and-pr.md) |
| Split a migration across multiple pull requests | [Multi-phase plan](skills/sahapap-mode/playbooks/multi-phase-plan.md) |
| Prevent a recurring mistake | [Learn and harden](skills/sahapap-mode/playbooks/learn-and-harden.md) |

### Sahapap commands

Use [sahapap-mode](skills/sahapap-mode/SKILL.md) to choose the workflow, or start with one of these 13 commands.

| Task | Skills |
| --- | --- |
| Understand a project | [how](skills/how/SKILL.md) traces the current code. [recall](skills/recall/SKILL.md) looks up earlier decisions in local sessions and project records. |
| Challenge a change | [interrogate](skills/interrogate/SKILL.md) tries to reproduce failures. [arena](skills/arena/SKILL.md) compares competing implementations. |
| Divide a large job | [parallel-swarm](skills/parallel-swarm/SKILL.md) coordinates isolated writers and handoffs. [figure-it-out](skills/figure-it-out/SKILL.md) compares repeated experiments against a fixed baseline. |
| Review comments | [comment-sicko](skills/comment-sicko/SKILL.md) reports findings without editing. [no-comments](skills/no-comments/SKILL.md) removes redundant narration when authorized and preserves unresolved constraints. |
| Improve instructions | [reflect](skills/reflect/SKILL.md) learns from a session. [skill-audit](skills/skill-audit/SKILL.md) proposes edits. [no-prose](skills/no-prose/SKILL.md) tests whether instructions change results. |
| Keep a record | [show-me-your-work](skills/show-me-your-work/SKILL.md) logs decisions and evidence. |
| Maintain the installation | [update-agent-skills](skills/update-agent-skills/SKILL.md) checks dependencies and updates selected skills. |

Parallel work and repeated experiments can consume substantial model usage. Check the scope before running them. Review local transcripts for private data before sharing results.

<details>
<summary>All 62 included upstream skills</summary>

**Matt Pocock · 15**

`code-review`, `codebase-design`, `diagnosing-bugs`, `domain-modeling`, `grilling`, `handoff`, `improve-codebase-architecture`, `pr`, `prototype`, `research`, `retro`, `tdd`, `to-tickets`, `wizard`, `writing-for-agents`

**Lauren Tan · 46**

`architect`, `automate-me`, `benchmark-checklist`, `blast-radius`, `bro`, `correct`, `create-formal-verification-skill`, `create-verification-skill`, `in-your-own-words`, `ketchup`, `ketchup-video`, `maintain-formal-verification-skill`, `maintain-verification-skill`, `make-bot-ui`, `reframe`, `sharpen`, `statechart`, `teach`, `technical-writing`, `typescript-best-practices`, `unslop`, `why`

`principle-attack-the-premise`, `principle-boundary-discipline`, `principle-build-the-lever`, `principle-encode-lessons-in-structure`, `principle-exhaust-the-design-space`, `principle-experience-first`, `principle-explain-the-number`, `principle-fix-root-causes`, `principle-foundational-thinking`, `principle-guard-the-context-window`, `principle-laziness-protocol`, `principle-make-operations-idempotent`, `principle-migrate-callers-then-delete-legacy-apis`, `principle-minimize-reader-load`, `principle-model-the-domain`, `principle-never-block-on-the-human`, `principle-outcome-oriented-execution`, `principle-prove-it-works`, `principle-redesign-from-first-principles`, `principle-separate-before-serializing-shared-state`, `principle-sequence-verifiable-units`, `principle-subtract-before-you-add`, `principle-test-behavior-not-implementation`, `principle-type-system-discipline`

**Anthropic · 1**

`claude-api` includes the prompt audit guide. No API key is needed to read it.

These selections follow [reviewed revisions](upstream.lock.json). The suite uses Matt’s `tdd` and keeps local versions of overlapping commands. Check existing plugins before installing to avoid duplicates.

</details>

## Contribute

[Report a bug or installation problem](https://github.com/Sahapap-Usadee/sahapap-skills/issues/new?template=bug.yml) · [Suggest an improvement](https://github.com/Sahapap-Usadee/sahapap-skills/issues/new?template=idea.yml)

[How to contribute](CONTRIBUTING.md) · [Project scope](SCOPE.md) · [Glossary](GLOSSARY.md) · [Design decisions](.agents/adr/README.md)

Maintaining this repo with an agent? Start with [AGENTS.md](AGENTS.md).

### Evaluate a change

Read [how we review upstream skills](.agents/references.md). The [short behavior check](evals/README.md) covers seven cases in one disposable Python project. It exercises stale callbacks, comment cleanup, read-only review and draft preservation. Run it manually when changing instructions or models. CI runs offline fixture checks and packed installs without calling a model.

## Credits and license

[Lauren Tan's pstack](https://github.com/cursor/plugins/tree/main/pstack) inspired the verification and review workflows. [Matt Pocock's skills](https://github.com/mattpocock/skills) shaped the debugging and test-first examples. [Anthropic's skills](https://github.com/anthropics/skills) informed the instruction audits.

[MIT license](LICENSE) · [Third-party notices](THIRD_PARTY_NOTICES.md)
