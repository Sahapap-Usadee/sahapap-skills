---
name: recall
description: "Reconstruct recent working context from local session transcripts, live git/PR state, and shared records, returning a tight current-state brief."
disable-model-invocation: true
---

# Recall

In the optional plugin bundle, resolve global skill paths against sibling skills first, then `~/.local/share/sahapap-skills/plugins/current/.agents/skills/`. Pass resolved paths to workers. Report missing dependencies without installing them.

Rebuild recent working context and return a tight capsule of where things stand and the next concrete move. Read only in-scope threads, then stop.

Your context lives in two records: local session transcripts (what you did and decided) and the shared record (git, PRs, issue tracker, docs, error tracking — where recurring bug tails and reverted fixes live). Do not reconstruct from transcripts alone.

## Transcript locations (discover exact `<slug>` via `ls`)

- **Antigravity:** `~/.gemini/antigravity/brain/<uuid>/.system_generated/logs/transcript.jsonl` (and handoff/report `.md` files in `~/.gemini/antigravity/brain/<uuid>/`)
- **Claude Code:** `~/.claude/projects/<slug>/*.jsonl`
- **Cursor:** `~/.cursor/projects/<slug>/agent-transcripts/<uuid>/<uuid>.jsonl`

## Steps

1. **Lock scope first.** Pin the time window (default: last 7 days), topic, and active workspace (never search another workspace's transcripts unless asked). State the scope back. Never quietly turn `"all"` into `"recent N"`. If the user already supplied a full state capsule, verify it against live state and skip transcript mining.
2. **Search recent transcripts.** Order candidates by modification time (`ls -t`), never by UUID name. Skip the current chat and obvious noise, grep for the topic first, and inspect only matching regions. For large histories, fan out across parallel read-only subagents so raw transcripts stay out of the main thread; each subagent returns one block per chat (`topic`, `goal`, `decisions`, `open threads`, `struggles/corrections`, `artifacts`, `chat UUID`). For 1–3 chats, search directly.
3. **Sweep the shared record** whenever the topic names a feature, file, subsystem, ticket, or bug. This is the default, not a judgment call, and `"my work on X"` does not exempt it. Check `git log`, open/recent PRs (`gh`), issue tracker, docs, and connected MCP sources in parallel asking: *"what is the current state, what has been tried and did not hold, and what are users still reporting?"* Null results are findings; note unavailable sources explicitly. Skip only for pure activity recall with no named target (`"what did I do this week"`).
4. **Verify against live state.** Cross-check branches, SHAs, working-tree status, and PR/ticket states with real `git`/`gh` commands. When the answer hinges on what an agent actually did (tools run, files read, errors hit), read the full raw transcript (`transcript.jsonl`), never a trimmed summary or handoff copy.
5. **Write the brief** using the contract below.

## Output contract

Lead with the capsule, then threads, problems, and next move:

- **Capsule:** a few scannable bullets — what this work is and where it stands now.
- **Threads:** one line each with one status tag: `[merged #N]`, `[open PR #N]`, `[in flight <branch>]`, `[verified, uncommitted]`, `[reverted #N]`, or `[planned, not started]`.
- **Problems:** key recurring issues — include user-reported symptoms and fixes that shipped and got reverted so the next attempt starts where the last one failed.
- **Next move:** the single highest-leverage concrete next action.

Keep adjacent features out unless they block this one. When output outgrows a screen, cut detail before cutting threads. Apply `~/.agents/skills/unslop/SKILL.md`, cite chat findings by UUID and shared-record findings by source (PR #, ticket ID, permalink), and redact private secrets/tokens before any public output.
