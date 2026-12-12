# What belongs here

**Understand the intent. Do the smallest thing that works. Prove it.**

Start with [sahapap-mode](skills/sahapap-mode/SKILL.md). People describe the outcome
and the boundaries. The agent picks a workflow, tests the behavior that matters
and leaves publishing decisions with the user.

## Where should a change live?

| Need | Best home |
| --- | --- |
| A repeatable check such as a broken skill link | A test or the installer |
| A new failure in a familiar workflow | A focused example or a change to that playbook |
| A technique used independently in several workflows | An existing specialist, or a new skill with evidence for a distinct job |
| Local build commands, team approvals or ticket conventions | The project that owns them |
| A host-specific installation quirk | The host adapter and its setup instructions |

Preserve a short path for small reversible work and stronger checks for risky changes.
Any proposed shortcut must preserve read-only requests, approval boundaries and honest
reporting when verification is missing.

## Compatibility

Within 1.x preserve the account-wide suite, ownership checks and seven playbooks.
See [direct routing](.agents/adr/0007-direct-routing.md) for how specialists are resolved.
If a change breaks one of those, document the reason, replacement, migration and
rollback before shipping a major version. A new workflow alone does not require one.

[Design decisions](.agents/adr/README.md) · [Contribute](CONTRIBUTING.md)
