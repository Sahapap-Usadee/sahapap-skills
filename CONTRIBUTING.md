# Contributing

Start with [scope](SCOPE.md). A useful issue includes the smallest reproducible
example, the host and installation method, expected behavior and what actually
happened. Replace private material with synthetic data.

## Make one change

1. Fork the repo and work on a branch in your clone. Installation is optional.
2. For skills, check [invocation](.agents/invocation.md). For examples, follow the
   [writing guide](.agents/writing-docs.md). Include an example of the failure you fixed.
3. Use Python 3.9+, Git, Bash, rsync and Ruby with its standard YAML library for
   the local tests. Node.js 22.20+ and npx are needed for packed installs.

```bash
python3 -B -m unittest discover -s tests -v
```

For navigation or catalog edits, run the focused checks first.

```bash
python3 -B -m unittest discover -s tests -p 'test_catalog.py' -v
```

For workflow changes, explain which decision the agent should make differently.
The [small evaluation](evals/README.md) lets you test that claim in isolation.
For installer changes use the [release checks](.agents/releasing.md) in a temporary home.

## Open a pull request

Show what broke, why this change helps, and how you verified it. Name any missing
checks. Keep PRs small and leave version bumps and publishing to the release maintainer.
If you reuse upstream material, retain its license and update the [notices](THIRD_PARTY_NOTICES.md).
