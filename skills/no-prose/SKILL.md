---
name: no-prose
description: "Audit agent-facing prose, replace mechanically enforceable rules with code, types, lints, or tests, and prune surviving text via blinded ablation. Use for /no-prose."
disable-model-invocation: true
---

# No prose

In the optional plugin bundle, resolve global skill paths against sibling skills first, then `~/.local/share/sahapap-skills/plugins/current/.agents/skills/`. Pass resolved paths to workers. Report missing dependencies without installing them.

Audit agent-facing instructions in scope, replace enforceable rules with code/types/lints/tests, and keep only prose that proves its value under blinded ablation.

Scope defaults to the repository root or caller-named files/directories.

## 1. Inventory and classify

List every agent-facing file in scope (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.agents/**`, `~/.agents/skills/**`, `.cursor/**`, architecture/spec docs). Record byte sizes before and after multi-file edits. Classify each individual claim into:
- **Restates code/types/tools** (already visible in repo or enforced by existing checks)
- **Mechanically enforceable** (convertible to types, lint, script, or test)
- **Irreducible judgment call** (policy, product rule, or unencodable operational guardrail)

## 2. Enforce first and delete dead prose

Read `~/.agents/skills/principle-encode-lessons-in-structure/SKILL.md` before ablating prose.

1. Delete claims that restate code, types, scripts, or rules existing linters/compilers already enforce.
2. Convert mechanically enforceable claims into types, lints (whose error message names the replacement), scripts, or tests. Prove each new check fails on a real violation, then delete the replaced prose completely. Never leave duplicate prose beside the check.
3. Never delete an operational, runtime, or security rule based on a speculative sketch for code you did not inspect or edit. Keep operational, risk, and policy guardrails until real enforcing code exists and passes verification.
4. Shrink always-on root files (`AGENTS.md`, `CLAUDE.md`) to concise survivors; keep task-specific guidance in on-demand skills (`disable-model-invocation: true` when user-triggered).

Stop here if zero prose survives or if reviewing a single short file whose only survivors are concise operational guardrails. When the caller asked only for an audit across multiple docs, close with a brief next-step pointer to Step 3 instead of padding the reply with an unrun plan.

## 3. Blinded ablation eval (when surviving prose still needs proof)

1. Pick 1–2 representative real tasks with an objective rubric and automated verification tests.
2. Pre-register the prune rule before running (e.g. drop the larger prose set unless its median beats the smaller set by >=2 points with zero test regressions).
3. Verify harness prompt isolation with a 1-turn probe on the exact target model (`inherit`, never a smaller proxy like `flash_lite`) to confirm zero parent-workspace rule/skill injection, and build single-commit orphan `/tmp` checkouts (`git archive <base-sha>` with LFS smudge disabled, zero history/remotes) differing only in the prose under test:
   - **A:** full current instructions and skills
   - **B:** domain-only instructions
   - **C:** minimal root instructions only, with zero skills and zero extra docs
4. **Wave-1 pilot & quota gate:** run 1 interleaved replicate per condition (`A1/B1/C1`) first. Confirm the task differentiates implementations (not a 100% automated ceiling) and check token burn against quota before launching Waves 2–3 (`N=3` per condition, 9 runs total).
5. Audit raw transcripts via `python3 ~/.agents/skills/no-prose/scripts/audit_transcripts.py --manifest <manifest.json> --out-dir <dir> --emit-blinded` with a fresh output directory and the resolved model ID in `expected_model`. Check the recorded tool arguments for forbidden paths and inspect indirect reads, shell expansions, git history and host injection separately. A zero match count alone cannot establish isolation. Review packet paths and content for remaining sensitive data before sharing.
6. Grade blinded diffs/artifacts only (`R1..RN.md`, stripped of branch names, SHAs, and self-reports) using automated checks plus an independent judge subagent (prefer another vendor/model family; disclose if same-vendor) in counterbalanced order (forward + reversed, averaged).

## 4. Report, prune, and encode

Report median scores, spreads, pass rates, byte deltas before/after, unused docs, leaks/blinding defects, and every case where extra text helped or hurt. Delete every doc/section failing the pre-registered prune rule — never rationalize keeping prose that missed the bar. Convert recurring replicate failures into automated checks instead of new prose.
