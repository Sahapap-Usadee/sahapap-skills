# Installation guide

## Full bundle

Run the [README command](README.md#install) on macOS, Linux or Windows. Installation requires Git, Node.js 22.20+, npm and Python 3.9+ (Windows 3.12+, local NTFS). Use Windows and WSL as separate installations. Bash is optional for shell helpers.

- Find 76 skill folders in `~/.agents/skills/` or `%USERPROFILE%\.agents\skills`. Start with `sahapap-mode/SKILL.md`. Claude Code gets 46 host-specific pstack folders and links to the rest. Grok Build desktop (formerly Cursor) gets links for the router and updater in `~/.cursor/skills/`. Links use Windows junctions or Unix symlinks.
- Run `/update-agent-skills` in compatible hosts or repeat the install command to update to the verified Stable release. Check `Active version` against the [latest release](https://github.com/Sahapap-Usadee/sahapap-skills/releases/latest). Upstream revisions are [pinned](upstream.lock.json). A newer upstream commit requires review before release.
- Ownership hashes live in `~/.local/share/sahapap-skills/installed.json`. Installation and removal stop on conflicting or modified folders. Move your customized folder outside the skill roots after backing it up. Repeat the command to restore the managed version. Avoid editing skills while an install is running.
- Preview removal below. Review the paths and remove `--dry-run` to remove managed files. Restart your agent.

```sh
npx --yes github:Sahapap-Usadee/sahapap-skills#stable --uninstall --dry-run
```

If you previously used this repository URL, back up any edits first. Remove separate project copies through the original installer. Clone into a fresh directory if your old checkout has a different history. Check installed files against the current release if an installer cached an earlier tag.

For a plugin cache, append `--plugin-cache` as well. Remove the plugin through your host separately. Developer checkouts use a different installer.

See [troubleshooting](#troubleshooting-and-updates), [1.x compatibility](SCOPE.md#compatibility) and the [changelog](CHANGELOG.md).

## Native plugins

Choose one installation method per agent to avoid duplicate skills. For plugins, prepare the pinned dependencies once without registering any global skills.

```bash
npx --yes github:Sahapap-Usadee/sahapap-skills#stable --plugin-cache
```

<details>
<summary>Codex</summary>

```bash
codex plugin marketplace add Sahapap-Usadee/sahapap-skills
codex plugin add sahapap-skills@sahapap
```

Restart Codex and select Sahapap Mode from the skill picker.

</details>

<details>
<summary>Claude Code</summary>

```bash
claude plugin marketplace add Sahapap-Usadee/sahapap-skills
claude plugin install sahapap-skills@sahapap
```

In a new session, type `/sahapap-skills:sahapap-mode` followed by your task.

</details>

<details>
<summary>Grok Build CLI (cursor-agent)</summary>

For Grok Build desktop, choose [Stable](README.md#install). If `cursor-agent --help` lists `--plugin-dir`, you can try the local CLI plugin separately. To do so, clone the `stable` branch and run the following from your project, replacing the path with your checkout.

```bash
cursor-agent --plugin-dir /absolute/path/to/sahapap-skills
```

</details>

Plugins use the host's update settings. When a release changes [the dependency lock](upstream.lock.json), repeat the cache command for the matching release. Dependencies live in `~/.local/share/sahapap-skills/plugins/current/`. The cache command audits them before activation.

## Developer setup

Choose this on macOS or Linux to follow main and live upstream versions.

You'll need Bash, Git, Python 3.9+, rsync, and Node.js 22.20+ with `npx`. The installer needs internet access. These steps were tested on macOS.

> [!IMPORTANT]
> This installs skills for your user account across projects. Back up any edits to [these skill folders](skills/update-agent-skills/scripts/owned-skills.txt) first. The default copy mode uses `rsync --delete` and can remove local files inside matching folders.

**1. Clone the repo and preview the changes.**

```bash
git clone https://github.com/Sahapap-Usadee/sahapap-skills.git
cd sahapap-skills
bash scripts/install.sh --with-upstream --dry-run
```

The preview prints the local file operations and the upstream command. It doesn't run that command.

**2. Install the skills and their dependencies.**

```bash
bash scripts/install.sh --with-upstream
```

Look for `STATUS: CLEAN (0 errors, 0 broken symlinks)`. This checks the files and links. Try the prompt below to check that your agent can use them.

<details>
<summary>What gets installed? Can I edit the skills?</summary>

The [installer](scripts/install.sh) copies this repo's skills into `~/.agents/skills/`. It links them into `~/.claude/skills/` and links `sahapap-mode` and `update-agent-skills` into `~/.cursor/skills/`.

The [updater](skills/update-agent-skills/scripts/update-skills.sh) fetches pstack into `~/.local/share/cursor-plugins`. It runs `npx --yes skills@latest` to install or update selected Matt Pocock skills and Anthropic's `claude-api`. GitHub CLI is optional for checking newly published skills.

If you plan to edit the skills, use this command **instead of step 2**. Keep the checkout in place. Your changes there will affect every project that uses those links.

```bash
bash scripts/install.sh --mode symlink --with-upstream
```

Omit `--with-upstream` only if you already have the dependencies. The final audit checks for them in both modes.

</details>


## Troubleshooting and updates

Check `git --version` and `npx --version`. If either is missing, install [Git](https://git-scm.com/downloads) or [Node.js](https://nodejs.org/en/download) and reopen the terminal. In PowerShell try `npx.cmd` if the script is blocked. If an old project installation still appears, check for a project copy before restarting your agent. Avoid mixing scopes for the same skill. The checks below are for the full bundle.

<details>
<summary>The full installer reports a conflict, or the skill doesn't appear</summary>

- **CONFLICT** means the installer found an existing or modified path. Inspect and back up the named directory before moving it aside. Run the preview again.
- **Missing skill** after installation? Restart your agent and check that `~/.agents/skills/sahapap-mode/SKILL.md` exists on the machine where the agent runs.
- **Audit failure** after installing without upstream dependencies? Rerun step 2 with your original install mode. If the audit still fails, check the first reported path.

Run the audit again without installing anything. In Windows PowerShell use the following command. Substitute `python` for `py -3` if needed.

```powershell
py -3 "$HOME/.agents/skills/update-agent-skills/scripts/audit-sahapap-mode.py"
```

On macOS or Linux run the following command.

```bash
python3 ~/.agents/skills/update-agent-skills/scripts/audit-sahapap-mode.py
```

</details>

<details>
<summary>Update Latest and its dependencies (manual installations only)</summary>

From a clean checkout, pull the latest version. In copy mode, rerun the installer. In symlink mode, existing links reflect edits immediately. Rerun the installer with `--mode symlink` to link new skills.

```bash
git pull --ff-only
```

Both preview and update compare pinned and current revisions for Matt, Lauren and Anthropic. A review notice lists changed paths and affected skills. The comparison leaves the installed files and pins untouched. Ask `/update-agent-skills` to review the differences before approving any edits. An incomplete reference check is reported as a failure.

Check for upstream updates. The skills CLI can return exit code 1 when updates are available.

```bash
bash ~/.agents/skills/update-agent-skills/scripts/update-skills.sh --check
```

Apply upstream updates and verify the result.

```bash
bash ~/.agents/skills/update-agent-skills/scripts/update-skills.sh
python3 ~/.agents/skills/update-agent-skills/scripts/audit-sahapap-mode.py
```

Run the offline regression tests from this repo. They use temporary home directories and simulate upstream commands.

```bash
python3 -B -m unittest discover -s tests -v
```

</details>
