# Reviewing upstream skills

Run `python3 -B scripts/check_references.py` before a release. It compares [reviewed revisions](../upstream.lock.json) with Git HEAD using temporary Git metadata. It does not execute upstream code or change installed files.

- Matt Pocock changes map to engineering and productivity skills. Check the selected names in [the installer](../scripts/stable.py).
- Lauren Tan changes map to pstack skills, Claude Code variants and the shared adapter. Review excluded names and owned overrides before adopting changes.
- Anthropic changes map to claude-api, including its shared prompt audit.
- Review changed licenses separately. Keep [notices](../THIRD_PARTY_NOTICES.md) current.

Exit 0 means no mapped changes. Exit 2 calls for review. Exit 1 means the comparison was incomplete. Inspect the [source map](../scripts/check_references.py) after upstream moves. A changed path can belong to a new or excluded skill.

Check the actual diff before proposing pin changes. Verify affected playbooks against the installed files. Update the lock only after approval. Run unit tests, the packed installer and the [bounded behavior check](../evals/README.md) for changed decisions.
