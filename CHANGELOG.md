# Changelog

## [1.2.4](https://github.com/Sahapap-Usadee/sahapap-skills/releases/tag/v1.2.4)

- Update [Matt Pocock’s skills](https://github.com/mattpocock/skills/commit/6634aff3416b6cd9cc6ac825ab68349096ff35eb). Code reviews can exceed 400 words per report. The architecture guide uses the skill name without a slash. When a saved value cannot be decoded, new wizard scripts prompt again on Enter to avoid clearing it.
- The Latest updater stops requesting the retired `setup-pre-commit` skill. Existing copies stay in place.
- Use the [install command](README.md#install) to update Stable. Regenerate existing wizard scripts to pick up the fix.

## [1.2.3](https://github.com/Sahapap-Usadee/sahapap-skills/releases/tag/v1.2.3)

- [Investigations](skills/sahapap-mode/playbooks/investigation.md#diagnosis) and [bug fixes](skills/sahapap-mode/playbooks/bug-fix.md) start with a direct check. If it cannot isolate the cause, use `diagnosing-bugs`. Reproduction, verification and independent review requirements still apply.
- [sahapap-mode](skills/sahapap-mode/SKILL.md#choose-the-workflow) skips `unslop` for short README passages when you supply all the facts. PR descriptions, Jira text and other README work still get a prose review.
- Update with the existing [install command](README.md#install). No migration is required.

## [1.2.2](https://github.com/Sahapap-Usadee/sahapap-skills/releases/tag/v1.2.2)

- Before marking an agent-prepared PR ready, [sahapap-mode](skills/sahapap-mode/playbooks/review-and-pr.md#independent-review) requires a fresh reviewer who checks the final change without the author's chat or conclusions. If independent review is unavailable, keep the PR in draft or unpublished.
- For high-risk changes, the reviewer chooses and runs a failure case. Reuse a passing review while the inputs and coverage still match. Merge requirements still apply.
- Update with the existing [install command](README.md#install). No migration is required.

## [1.2.1](https://github.com/Sahapap-Usadee/sahapap-skills/releases/tag/v1.2.1)

- [sahapap-mode](skills/sahapap-mode/SKILL.md#choose-the-workflow) now uses the bundled `unslop` skill once when drafting or revising PR descriptions, Jira text and READMEs. It polishes prose before preview or delivery while preserving the language, template, exact requirements, commands, links and evidence.
- Update with the existing [install command](README.md#install). No migration or change to publication permissions is required.

## [1.2.0](https://github.com/Sahapap-Usadee/sahapap-skills/releases/tag/v1.2.0)

- [Lead a batch of fixes](README.md#lead-a-batch-of-changes) with limits on workers, time and delivery. Continue independent work when one item stalls. Check ownership and local changes before resuming.
- [Share project skills across worktrees](skills/sahapap-mode/worker.md) while testing the files and revision assigned to each worker.
- [Check PR readiness](skills/sahapap-mode/playbooks/review-and-pr.md#readiness) against the current base and head. Confirm remote actions before retrying. Unattended merges require a non-author verdict on the final change and permission to merge.
- [Diagnose races](skills/sahapap-mode/playbooks/bug-fix.md) by replaying distinct callback orders before and after a fix. The [offline check](evals/README.md) now catches a stale response after clearing and retrying the same query.
- Keep installation checks in setup and maintenance. Start [handoffs](skills/recall/SKILL.md) from live state and consult history only for missing context.
- All 76 skills, seven playbooks and upstream pins are unchanged in scope. Use the existing [install command](README.md#install) to update. No migration is required.

## [1.1.1](https://github.com/Sahapap-Usadee/sahapap-skills/releases/tag/v1.1.1)

- Try [PR reviews and Jira bug fixes](README.md#use-it-in-your-project) with short prompts and sample findings. See how repeating a search can expose a stale response.
- Find [Grok Build desktop](INSTALL.md#full-bundle) under its new name. Existing Cursor paths still apply.
- Documentation only. Skills, dependency pins and installation behavior are unchanged. No migration is required.

## [1.1.0](https://github.com/Sahapap-Usadee/sahapap-skills/releases/tag/v1.1.0)

- [Coordinate parallel work](skills/parallel-swarm/SKILL.md) with one writer per scope. Wait for prerequisite writes, confirm ownership on resume and recheck only affected results.
- [Diagnose stale responses](skills/sahapap-mode/playbooks/bug-fix.md) by controlling callback order, clearing inputs and repeating queries. The [evaluation](evals/cases.md) covers misleading green tests and interrupted handoffs.
- [Scale verification by risk](skills/sahapap-mode/SKILL.md#verification-by-risk). Routine edits can finish with focused checks. Callback races still require independent review, and local changes invalidate affected checks and reviews.
- Keep all 76 skills, seven playbooks and the existing [install command](README.md#install). No migration is required.

## [1.0.0](https://github.com/Sahapap-Usadee/sahapap-skills/releases/tag/v1.0.0)

- Install [76 skills](README.md#browse-the-skills) across projects on macOS, Windows and Linux with [one command](README.md#install).
- Start with `sahapap-mode` or call specialists directly. Seven playbooks cover investigation, fixes, features, refactoring, reviews, planning and instruction improvements.
- Preview updates and removals. The installer checks for modified or conflicting folders before replacing files.
- Review upstream changes against pinned revisions for Matt Pocock, Lauren Tan and Anthropic.
