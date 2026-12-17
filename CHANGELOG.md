# Changelog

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
