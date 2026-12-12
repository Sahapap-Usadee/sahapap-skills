# Playbook: Investigation

**Read-only. Answer from code, git history, and primary sources. Make zero source edits.**

1. **Classify and load the matching skill:**
   - How a subsystem works today → trace directly, or read `~/.agents/skills/how/SKILL.md` and dispatch its brief to a fresh read-only subagent (never tell a leaf worker to spawn subagents).
   - Why something was built or changed → read `~/.agents/skills/why/SKILL.md` and trace git commits, PRs, and records.
   - External library, API, or standard → read `~/.agents/skills/research/SKILL.md` and verify against primary sources.
   - Catching up on past work → read `~/.agents/skills/recall/SKILL.md`.
2. **Verify every claim against real files or commands.** Never guess symbol names, runtime paths, or config values.
3. **Synthesize concisely.** Separate `measured` facts from `inferred` conclusions and state what the record does not answer. For option comparisons, include a trade-offs table and one clear recommendation.
4. **Polish clarity.** Apply `~/.agents/skills/unslop/SKILL.md` standards: short declarative sentences, cited paths/URLs, zero filler.

**Completion criterion:** every claim cited to a verified file, commit, command output, or primary URL, with no changes from the initial state, including pre-existing edits and untracked files.
