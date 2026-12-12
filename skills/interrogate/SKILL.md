---
name: interrogate
description: "Adversarial review: independent adversaries try to break a change or design, and only findings proven by an actual failing run survive. Report findings without applying fixes."
disable-model-invocation: true
---

# Interrogate

Adversaries try to break a change or design. Only findings proven by an actual run survive. Report findings; do not apply fixes.

## 1. Frame

Scope is what the user names; otherwise the current branch diff from merge-base with the base branch, including uncommitted working-tree changes. State the change's intent in one tight paragraph from the user message, commits, and PR/ticket context. Ask the user if the intent is unclear.

## 2. Fan out adversaries

Spawn 2–3 fresh subagents in parallel, each in its own isolated workspace (git worktree/share/branch or `/tmp/interrogate-<slug>/adv-<n>/` containing the scoped uncommitted changes). Prefer diverse focus angles (e.g. concurrency/state, edge-case inputs/boundary failures, security/auth/error paths) without restricting any adversary from chasing other breaks it spots. Give every adversary the scope, the intent, and this brief:

> Break this change. Prove every finding with a real run against the actual code: a failing test, minimal repro script, or real command output showing wrong behavior. For a design or plan, run a quick prototype or probe the real tree. Keep repros inside your own isolated workspace. Report each finding with: title, exact command, observed output, and expected output per intent. Omit anything you did not run (no style, naming, structure, or speculative future risks). Zero findings is a valid result.

## 3. Re-verify every finding

Re-run each reported command yourself on the target code. Keep every verified finding across all adversaries when the real output reproduces the failure and violates the stated intent. Drop everything else and merge duplicate root causes.

## 4. Output

- **Intent:** concise restatement.
- **Verified findings:** title, exact command, observed output, why it breaks intent, and the adversaries that found it (or `No verified findings`).
- **Dropped:** count per adversary and brief reason.
