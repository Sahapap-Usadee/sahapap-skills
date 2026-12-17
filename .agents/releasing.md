# Releasing

## Release cadence

Group related changes under Unreleased until there is a user-facing reason to publish. Documentation edits and routine internal maintenance can ship on main without a release. Use the GitHub Latest release and the verified Stable branch as the release baseline. Use a new tag for each release.

## Prepare locally

1. Confirm the requested scope and release authorization. Compare with the last tag.
   Choose a patch for fixes, a minor for compatible additions, or a major for a
   [compatibility break](../SCOPE.md#compatibility).
2. Check [upstream changes](references.md) before preparing the release. Align package.json, the three plugin manifests and the Claude marketplace entry.
   Update the [changelog](../CHANGELOG.md). Keep public commands on `#stable`
   and pin historical examples to commits.
3. For a major release, add a migration link near Install. Explain affected users,
   before and after commands, rollback, and what happens to local edits. Keep
   the previous major's installation guide reachable by commit.
4. Run the [local tests](../CONTRIBUTING.md#make-one-change). Run `python3 -B scripts/check_public.py` after staging. It checks common patterns in the index only. Inspect the staged diff,
   package contents and commit identity for private details. Review any upstream
   change with its license. Never include real session transcripts.

## Exercise the package

From the checkout, run this in a fresh shell. A checkout linked to the maintainer's
real home must stay untouched. Substitute the previous Stable tag when one exists. For the first release, test two consecutive installs from the packed file.

```bash
set -eu
sandbox=$(mktemp -d)
package=$(npm pack --silent --pack-destination "$sandbox")
cd "$sandbox"
export HOME="$sandbox"
previous=github:Sahapap-Usadee/sahapap-skills#stable
npx --yes "$previous"
npx --yes "file:$sandbox/$package"
python3 ~/.agents/skills/update-agent-skills/scripts/audit-sahapap-mode.py
npx --yes "file:$sandbox/$package" --uninstall
npx --yes "$previous"
python3 ~/.agents/skills/update-agent-skills/scripts/audit-sahapap-mode.py
```

Verify the active files against both revisions. Inspect the package for unexpected
files. Remove only the disposable directory created for this run. CI separately
checks the installed router and playbooks against source and exercises the packed bundle on macOS, Ubuntu and Windows. Tag builds exercise the public npx command. The isolated plugin cache runs on Ubuntu.

## Publish an approved release

Push the reviewed commit and wait for its checks. Tag that exact SHA, verify tag CI
and repeat the README install from the public tag in a fresh profile. Confirm both
the tag and branch point to the intended commit before announcing the release.
Publish notes with migration steps, test evidence and known limitations. Check the
public Latest release and follow its README links. Leave a failed tag intact and
investigate before retrying publication.

## Recover a stalled CI queue

During an approved release, if a branch or tag check stays `queued` for over 5 minutes
with no runner and no started steps, recheck the ref, SHA and current attempt.
If it still matches and all other jobs are successful or equally stalled, run
`gh run cancel <run-id>`, wait for `cancelled`, then `gh run rerun <run-id>` once.
Resume monitoring all required platforms. If the queue stalls again, report the
run URL and blocked jobs. Never cancel active jobs or retry test failures this way.

## Check the Stable branch

Publish the verified tag as Latest. [Publish Stable](../.github/workflows/stable.yml)
checks the tag build and advances the branch by fast-forward only.
A prerelease or an older release leaves the branch alone. If the run failed,
verify Latest and its tag checks, then rerun with `gh workflow run stable.yml --ref main`.
Confirm the remote branch points to the tag commit and try the README command
in a fresh profile. Check the lockfile SHA. Never force-push this branch.
