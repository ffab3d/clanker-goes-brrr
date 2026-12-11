# Set up the bundle for Codex

Keep a complete checkout of `clanker-goes-brrr`. Skills refer to sibling skills, role briefs, playbooks, and scripts, so copying only `poteto-mode/SKILL.md` produces an incomplete workflow.

## Use the checkout directly

This works when the current Codex surface can read the checkout, even before skill discovery is configured:

```text
Read /absolute/path/clanker-goes-brrr/skills/poteto-mode/SKILL.md and use it to add a --json flag to this command. Preserve the existing text output and verify both forms.
```

Use the real absolute path. Codex follows the relative links from the source bundle. Reading a file does not register it as an installed skill.

## Make skills discoverable

Codex CLI and IDE skill discovery uses `.agents/skills` for repository skills and `~/.agents/skills` for user skills. The [official skills documentation](https://learn.chatgpt.com/docs/build-skills) supports symlinked skill folders. From the target project's root, link the entry points to a complete checkout:

```bash
poteto_bundle='/absolute/path/clanker-goes-brrr'
for poteto_skill in poteto-mode poteto-help setup-pstack; do
  poteto_link=".agents/skills/$poteto_skill"
  if [ -e "$poteto_link" ] || [ -L "$poteto_link" ]; then
    printf 'Keeping existing path: %s\n' "$poteto_link"
  elif [ ! -f "$poteto_bundle/skills/$poteto_skill/SKILL.md" ]; then
    printf 'Missing source skill: %s\n' "$poteto_skill" >&2
  else
    mkdir -p .agents/skills &&
      ln -s "$poteto_bundle/skills/$poteto_skill" "$poteto_link"
  fi
done
```

Use a real absolute checkout path. The loop preserves existing files, directories, and symlinks, including dangling links; inspect an existing entry before replacing it. It also checks that the source skill exists before linking. Link additional skill folders the same way when you want to invoke them directly. Resolve each selected skill to its canonical real checkout path before following its relative resources.

Once discovery lists the skill, invoke it with `$poteto-mode` or select it through `/skills`. For another Codex surface, use its offered skill picker or the direct path approach above. Verify discovery before relying on a shorthand.

## Package distribution

The root [`plugin.json`](../../plugin.json) uses the portable Agent Plugins format. OpenAI's [package reference](https://developers.openai.com/plugins/deploy/submission#package-identity-and-components) recognizes that manifest and discovers its `skills/` directory. Keep the complete bundle when packaging it. A manifest in a checkout does not by itself install or publish the plugin; this repository change performs neither action.

## Check the project

```text
$setup-pstack
```

[`setup-pstack`](../../skills/setup-pstack/SKILL.md) checks applicable repository instructions, available tools, and how the project proves behavior. It uses the session's active model and does not require a separate model roster.

Setup should identify the command or app flow that verifies the first task. If a repeatable check is missing, [`create-verification-skill`](../../skills/create-verification-skill/SKILL.md) can build one for the project. Formal verification is a separate choice for a property such as job ownership or retry safety; use it when the risk calls for it.

Read applicable `AGENTS.md` instructions before editing a target. Keep project-specific commands and constraints close to the project. The [runtime guidance](../codex-runtime.md) covers instruction scope, capabilities, and persistence.

## Run a small real task

```text
$poteto-mode add a --json flag to this command. text output stays byte-identical. verify both against the sample project.
```

A successful first run ends with the change, observed verification results, and any remaining limitation. It should not end with a plan and an offer to start implementing.

## Keep the cost proportionate

Use one worker for straightforward work. Add parallel workers for independent scopes or fresh review that reduces a concrete risk. Inherit the active model unless you have explicitly chosen a supported alternative. Once the requested behavior and required project checks pass, further testing needs a reason.

Next: [Route work through poteto-mode](02-poteto-mode.md).
