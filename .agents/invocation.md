# Skill invocation

A user picks a skill directly. Once selected, the [router](../skills/sahapap-mode/SKILL.md)
reads its own local references. That read does not give permission
to edit files, call another agent or publish.

## Add or rename an owned skill

1. Use the same unique lowercase name for the folder and the YAML name.
   Supply a description and `disable-model-invocation: true`.
   Set `policy.allow_implicit_invocation: false` in the skill's agents/openai.yaml.
2. Update the [sorted manifest](../skills/update-agent-skills/scripts/owned-skills.txt) and
   [README catalog](../README.md#browse-the-skills). Check the [compatibility contract](../SCOPE.md#compatibility)
   before retiring a name.
3. Link new playbooks from the router and README. A specialist only needs a router
   entry when the workflow calls it. Test direct invocation as well as routing.
4. Follow [skill lookup](../skills/sahapap-mode/SKILL.md#skill-lookup) to read installed skills directly. Use the same lookup rules for playbooks, developer links and plugin caches.

Keep host-specific instructions in adapters. A new host needs a discovery check.
An enabled plugin alone cannot establish that a model followed a playbook.
