---
name: recall
description: "Reconstruct recent working context from local session transcripts, live git/PR state, and shared records, returning a tight current-state brief."
disable-model-invocation: true
---

# Recall

In the optional plugin bundle, resolve global skill paths against sibling skills first, then `~/.local/share/sahapap-skills/plugins/current/.agents/skills/`. Pass resolved paths to workers. Report missing dependencies without installing them.

Rebuild recent working context and return a tight capsule of where things stand and the next concrete move. Read only authorized records in scope. Return the brief without resuming execution.

Your context lives in two records: local session transcripts (what you did and decided) and the shared record (git, PRs, issue tracker, docs, error tracking — where recurring bug tails and reverted fixes live). Do not reconstruct from transcripts alone.

## Transcript locations (discover exact `<slug>` via `ls`)

- **Antigravity:** `~/.gemini/antigravity/brain/<uuid>/.system_generated/logs/transcript.jsonl` (and handoff/report `.md` files in `~/.gemini/antigravity/brain/<uuid>/`)
- **Claude Code:** `~/.claude/projects/<slug>/*.jsonl`
- **Cursor:** `~/.cursor/projects/<slug>/agent-transcripts/<uuid>/<uuid>.jsonl`

## Steps

1. **Lock scope first.** Pin the time window (default: last 7 days), topic, and active workspace (never search another workspace's transcripts unless asked). State the scope back. Never quietly turn `"all"` into `"recent N"`. For a handoff with a checkpoint start at step 5. Consult history only to resolve a missing decision.
2. **Search recent transcripts only when authorized.** Order candidates by modification time (`ls -t`), never by UUID name. Skip the current chat and obvious noise, grep for the topic first, and inspect only matching regions. For large histories, when authorized to delegate and share these records, fan out across parallel read-only subagents so raw transcripts stay out of the main thread; each subagent returns one block per chat (`topic`, `goal`, `decisions`, `open threads`, `struggles/corrections`, `artifacts`, `chat UUID`). For 1–3 chats, search directly.
3. **Sweep the authorized shared record** whenever the topic names a feature, file, subsystem, ticket, or bug. Respect local-only limits and access boundaries. Check `git log`, open/recent PRs (`gh`), issue tracker, docs, and connected MCP sources in parallel asking: *"what is the current state, what has been tried and did not hold, and what are users still reporting?"* Null results are findings; note unavailable sources explicitly. Skip only for pure activity recall with no named target (`"what did I do this week"`).
4. **Verify against live state.** Cross-check branches, SHAs, working-tree status, and PR/ticket states with real `git`/`gh` commands. When the answer hinges on what an agent actually did (tools run, files read, errors hit), verify against the authorized original record. Mark unavailable evidence unverified.
5. **For a handoff**, compare the checkpoint to live ownership, inputs, local outputs and pending checks. Flag uncertain ownership and stale evidence. Return the gaps to the coordinator.

## Output contract

Lead with the capsule, then threads, problems, and next move:

- **Capsule:** a few scannable bullets — what this work is and where it stands now.
- **Threads:** one line each with one status tag: `[merged #N]`, `[open PR #N]`, `[in flight <branch>]`, `[verified, uncommitted]`, `[reverted #N]`, or `[planned, not started]`.
- **Problems:** key recurring issues — include user-reported symptoms and fixes that shipped and got reverted so the next attempt starts where the last one failed.
- **Next move:** the single highest-leverage concrete next action.

Keep adjacent features out unless they block this one. When output outgrows a screen, cut detail before cutting threads. Cite chat findings by UUID and shared-record findings by source (PR #, ticket ID, permalink), and redact private secrets/tokens before any public output.
