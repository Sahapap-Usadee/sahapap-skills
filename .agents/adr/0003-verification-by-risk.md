# 0003 · Choose checks by risk

A small change can affect every request or cross an authorization boundary.

## Decision

Use a focused check for reversible work. Require failure cases and independent verification for risky behavior. Report missing review explicitly.

## Trade-off

Line counts alone miss one-line races. A full panel for every typo adds avoidable work.

## When to revisit

Revisit when a missed failure or repeated unnecessary check reveals a bad risk trigger.

See [Review playbook](../../skills/sahapap-mode/playbooks/review-and-pr.md).
