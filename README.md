# [![sahapap-mode](docs/sahapap-mode.svg)](skills/sahapap-mode/SKILL.md)

[![Release](https://img.shields.io/github/v/release/Sahapap-Usadee/sahapap-skills)](https://github.com/Sahapap-Usadee/sahapap-skills/releases/latest) [![Verify skills](https://github.com/Sahapap-Usadee/sahapap-skills/actions/workflows/check.yml/badge.svg)](https://github.com/Sahapap-Usadee/sahapap-skills/actions/workflows/check.yml) [Changelog](CHANGELOG.md)

**Give your coding agent a bug. Get back a way to reproduce it, a fix, and the evidence that it worked.**

[**Read the main skill**](skills/sahapap-mode/SKILL.md) · [Install](#install) · [Examples](#use-it-in-your-project) · [Skills](#browse-the-skills)

[sahapap-mode](skills/sahapap-mode/SKILL.md) chooses a workflow for your request and checks the result where you saw the problem. Start with a symptom, the expected behavior and a boundary.

```text
/sahapap-mode
Search for "cat", then "cats".
When "cat" finishes last, it
overwrites the newer results.
Reproduce it locally. Make the
latest search win. Run the same
check again and show both results.
```

**What to look for** · A failing test with reversed responses, the same test passing after the fix, and a clear statement about whether the agent tried the search in the app.

[See the bug-fix playbook](skills/sahapap-mode/playbooks/bug-fix.md) · [Try a read-only task](#try-it-here)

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

Use `$sahapap-mode` in Codex. Repeat the install command to update. Add `--dry-run` to preview.

[Update or remove](INSTALL.md#full-bundle) · [Troubleshooting](INSTALL.md#troubleshooting-and-updates) · [Plugins](INSTALL.md#native-plugins)

## Use it in your project

Start with `sahapap-mode`. Tell it what you saw, what should happen, and where to stop. It reads your project's instructions and picks a playbook. The examples use Claude Code syntax. In Codex, replace the leading `/` with `$`.

### Investigate a bug before editing

```text
/sahapap-mode A user signs out while a
request is pending. The next user briefly
sees the previous user's favorites.
Trace the data. Cite the code and propose
a test. Stop before editing.
```

With only a trace, expect a source location where available, a hypothesis and the missing check. Once the diagnosis makes sense, continue in the same chat.

```text
/sahapap-mode Add the failing test.
Complete the old request after the new
user signs in. Fix the cause. Show the
test before and after the fix.
Don't commit or push.
```

### Add a feature with a clear boundary

```text
/sahapap-mode Add a "Clear filters" button
to the search page. Clear the filters,
keep the search text, and fetch results
once. Test all three behaviors.
Leave the API unchanged.
```

### Review a change without modifying it

```text
/sahapap-mode Review my uncommitted changes.
Can a double-click submit two orders?
Trace the click through to the API.
Show the failure sequence and cite the
relevant lines. Don't edit or publish.
```

An isolated low-risk edit can finish with a focused check. A one-line race still needs failure cases, runtime evidence and an independent reviewer. If delegation is unavailable, expect a pending review with the request, diff and checks for a fresh reviewer. [See how risk sets the checks](skills/sahapap-mode/SKILL.md#verification-by-risk).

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

The full install links playbook decisions to the installed specialists. For example, [bug fix](skills/sahapap-mode/playbooks/bug-fix.md) uses `diagnosing-bugs` for hard or intermittent failures. The installer preserves the router and all seven playbooks exactly as written here. Your agent controls which commands appear in its picker.

### Choose a playbook

| I want to… | Playbook |
| --- | --- |
| Trace how a feature works | [Investigation](skills/sahapap-mode/playbooks/investigation.md) |
| Reproduce a failure and prevent it from coming back | [Bug fix](skills/sahapap-mode/playbooks/bug-fix.md) |
| Add behavior in small, testable steps | [Feature](skills/sahapap-mode/playbooks/feature.md) |
| Change the structure while preserving behavior | [Refactoring](skills/sahapap-mode/playbooks/refactoring.md) |
| Review a diff or prepare a pull request | [Review and PR](skills/sahapap-mode/playbooks/review-and-pr.md) |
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
