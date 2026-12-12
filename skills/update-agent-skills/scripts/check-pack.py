#!/usr/bin/env python3
import os, re, sys, glob

HOME = os.path.expanduser("~")
AGENTS_SKILLS = os.path.join(HOME, ".agents", "skills")
SAHAPAP = os.path.join(AGENTS_SKILLS, "sahapap-mode")
CLAUDE_SKILLS = os.path.join(HOME, ".claude", "skills")
CURSOR_SKILLS = os.path.join(HOME, ".cursor", "skills")
FLUTTER_PLUGIN = os.path.join(HOME, ".gemini", "config", "plugins", "flutter", "skills")
GEMINI_SKILLS = os.path.join(HOME, ".gemini", "config", "skills")

SAHAPAP_PROSE_BUDGET_BYTES = 30_000
EXPECTED_AUTO_LOAD = {
    "code-review", "codebase-design", "diagnosing-bugs", "domain-modeling",
    "grilling", "pr", "prototype", "research", "tdd", "wizard", "writing-for-agents",
}

def is_link(path):
    return os.path.islink(path) or (os.name == "nt" and os.path.isjunction(path))


errors = []
warnings = []

# Copy installations share their parent directory with unrelated upstream skills.
with open(os.path.join(os.path.dirname(__file__), "owned-skills.txt"), encoding="utf-8") as manifest:
    owned_leaves = tuple(name for name in manifest.read().splitlines() if name != "sahapap-mode")

for d in (CLAUDE_SKILLS, CURSOR_SKILLS):
    link = os.path.join(d, "sahapap-mode")
    if not is_link(link) or os.path.realpath(link) != os.path.realpath(SAHAPAP):
        errors.append(f"Broken/missing sahapap-mode symlink: {link}")

updater = os.path.join(CURSOR_SKILLS, "update-agent-skills")
if not is_link(updater) or os.path.realpath(updater) != os.path.realpath(os.path.join(AGENTS_SKILLS, "update-agent-skills")):
    errors.append(f"Broken/missing Cursor updater link: {updater}")

for name in owned_leaves:
    src = os.path.join(AGENTS_SKILLS, name, "SKILL.md")
    if not os.path.isfile(src):
        errors.append(f"Missing owned leaf skill: {src}")
    cl = os.path.join(CLAUDE_SKILLS, name)
    if not is_link(cl) or os.path.realpath(cl) != os.path.realpath(os.path.join(AGENTS_SKILLS, name)):
        errors.append(f"Missing/mismatched Claude symlink for {name}: {cl}")

# 2. Check no colliding/banned skills in ~/.agents/skills
for banned in ("swarm", "poteto-mode", "poteto-help", "setup-pstack"):
    p = os.path.join(AGENTS_SKILLS, banned)
    if os.path.lexists(p):
        errors.append(f"Banned/colliding skill still present: {p}")

# 3. Check zero duplicates against Flutter plugin & ~/.gemini/config/skills
if os.path.isdir(FLUTTER_PLUGIN):
    dups = sorted(set(os.listdir(AGENTS_SKILLS)) & set(os.listdir(FLUTTER_PLUGIN)) - {".DS_Store"})
    if dups:
        errors.append(f"Flutter plugin duplicates in ~/.agents/skills: {dups}")
if os.path.isdir(GEMINI_SKILLS):
    dups = sorted(
        k for k in (set(os.listdir(AGENTS_SKILLS)) & set(os.listdir(GEMINI_SKILLS)) - {".DS_Store"})
        if os.path.realpath(os.path.join(AGENTS_SKILLS, k)) != os.path.realpath(os.path.join(GEMINI_SKILLS, k))
    )
    if dups:
        errors.append(f"Divergent Gemini config skill duplicates in ~/.agents/skills: {dups}")

# 4. Warn on macOS Finder .DS_Store without failing the audit
for ds in (os.path.join(AGENTS_SKILLS, ".DS_Store"), os.path.join(SAHAPAP, ".DS_Store")):
    if os.path.exists(ds):
        warnings.append(f"macOS .DS_Store present (harmless): {ds}")

# 5. Collect all ~/.agents/skills/<relpath> references inside sahapap-mode & owned_leaves
md_files = sorted(glob.glob(os.path.join(SAHAPAP, "*.md")) + glob.glob(os.path.join(SAHAPAP, "playbooks", "*.md")))
owned_leaf_files = [os.path.join(AGENTS_SKILLS, n, "SKILL.md") for n in owned_leaves]
referenced_global = set()
skill_pattern = re.compile(r"~/.agents/skills/([a-z0-9-]+)/SKILL\.md")
path_pattern = re.compile(r"~/.agents/skills/([a-z0-9-]+/[A-Za-z0-9._/<>*-]+)")
for fp in md_files + owned_leaf_files:
    if not os.path.isfile(fp):
        continue
    txt = open(fp, encoding="utf-8").read()
    rel_src = os.path.relpath(fp, AGENTS_SKILLS)
    for m in skill_pattern.findall(txt):
        referenced_global.add(m)
    for rel_target in set(path_pattern.findall(txt)):
        if "<" in rel_target or "*" in rel_target:
            continue
        target = os.path.join(AGENTS_SKILLS, rel_target)
        if not os.path.isfile(target):
            errors.append(f"Broken global skill path in {rel_src}: ~/.agents/skills/{rel_target}")

# 6. Check leak patterns in sahapap-mode + all owned_leaves + all referenced_global skills
leak_patterns = [
    (re.compile(r"\bpoteto-mode\b", re.I), "poteto-mode"),
    (re.compile(r"pstack-models\.mdc", re.I), "pstack-models.mdc"),
    (re.compile(r"plugins/cache/", re.I), "plugins/cache/"),
    (re.compile(r'subagent_type\s*[:=]\s*["\']?(?:comment-sicko|generalPurpose|poteto-agent)', re.I), "Cursor Task subagent_type"),
    (re.compile(r"grok-4\.\d", re.I), "hardcoded grok slug"),
]

# update-agent-skills legitimately names blocklisted upstream skills (e.g. poteto-mode)
leak_exempt = {os.path.realpath(os.path.join(AGENTS_SKILLS, "update-agent-skills", "SKILL.md"))}

strict_files = list(md_files) + owned_leaf_files
strict_set = {os.path.realpath(fp) for fp in strict_files if os.path.isfile(fp)}
for fp in strict_files:
    if not os.path.isfile(fp):
        continue
    txt = open(fp, encoding="utf-8").read()
    if os.path.realpath(fp) not in leak_exempt:
        for rx, label in leak_patterns:
            if rx.search(txt):
                errors.append(f"Leak ({label}) in {fp}")
    if re.search(r"\bSkill tool\b", txt):
        errors.append(f"Claude-only 'Skill tool' reference in {fp}")

for name in sorted(referenced_global):
    fp = os.path.join(AGENTS_SKILLS, name, "SKILL.md")
    if not os.path.isfile(fp) or os.path.realpath(fp) in strict_set:
        continue
    txt = open(fp, encoding="utf-8").read()
    for rx, label in leak_patterns:
        if rx.search(txt):
            errors.append(f"Leak ({label}) in referenced skill {name} ({fp})")

# 7. Validate YAML frontmatter on sahapap-mode + owned_leaves + required/installed off-domain dmi skills
required_dmi = ("claude-api",)
optional_off_domain = (
    "git-guardrails-claude-code", "migrate-to-shoehorn",
    "scaffold-exercises", "setup-pre-commit", "resolving-merge-conflicts",
)
fm_rx = re.compile(r"\A---\r?\n(.*?)\r?\n---(?:\r?\n|\Z)", re.S)
dmi_rx = re.compile(r"^disable-model-invocation:\s*true\s*$", re.M)
name_rx = re.compile(r"^name:\s*\S+", re.M)
desc_rx = re.compile(r"^description:\s*\S+", re.M)
dmi_targets = list(("sahapap-mode",) + owned_leaves + required_dmi) + [
    n for n in optional_off_domain if os.path.isfile(os.path.join(AGENTS_SKILLS, n, "SKILL.md"))
]
for name in dmi_targets:
    fp = os.path.join(AGENTS_SKILLS, name, "SKILL.md")
    if not os.path.isfile(fp):
        errors.append(f"Missing SKILL.md for frontmatter check: {name}")
        continue
    txt = open(fp, encoding="utf-8").read()
    m = fm_rx.match(txt)
    if not m:
        errors.append(f"Invalid/missing YAML frontmatter fences: {name}")
        continue
    fm = m.group(1)
    if not name_rx.search(fm) or not desc_rx.search(fm):
        errors.append(f"Frontmatter missing name/description: {name}")
    if not dmi_rx.search(fm):
        errors.append(f"Skill missing disable-model-invocation: true: {name}")

# 8. Prose byte-budget & unexpected auto-load drift check
sahapap_bytes = sum(os.path.getsize(fp) for fp in md_files if os.path.isfile(fp))
if sahapap_bytes > SAHAPAP_PROSE_BUDGET_BYTES:
    warnings.append(
        f"sahapap-mode prose budget exceeded: {sahapap_bytes:,}B > {SAHAPAP_PROSE_BUDGET_BYTES:,}B — run /no-prose"
    )

auto_loaded = []
unexpected_auto = []
for entry in sorted(os.listdir(AGENTS_SKILLS)):
    sk = os.path.join(AGENTS_SKILLS, entry, "SKILL.md")
    if not os.path.isfile(sk):
        continue
    txt = open(sk, encoding="utf-8", errors="ignore").read()
    m = fm_rx.match(txt)
    fm = m.group(1) if m else ""
    if not dmi_rx.search(fm):
        auto_loaded.append(entry)
        if entry not in EXPECTED_AUTO_LOAD and not entry.startswith("twg"):
            unexpected_auto.append(entry)

if unexpected_auto:
    warnings.append(
        f"Unexpected AUTO-LOAD skills missing disable-model-invocation: true: {unexpected_auto}"
    )

if errors:
    print("STATUS: ISSUES")
    for e in errors:
        print(f"  - {e}")
    sys.exit(1)

for w in warnings:
    print(f"WARN: {w}")
print(
    f"STATUS: PASS (checked {len(md_files)} sahapap-mode docs [{sahapap_bytes:,}B/{SAHAPAP_PROSE_BUDGET_BYTES:,}B], "
    f"{len(owned_leaves)} owned leaves, {len(referenced_global)} referenced global skills, "
    f"{len(auto_loaded)} global auto-load skills, 0 leaks, 0 broken refs, 0 duplicates)"
)
