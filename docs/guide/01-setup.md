# Set up the bundle for Codex

Keep a complete checkout of `clanker-goes-brrr`. Skills refer to sibling skills, role briefs, playbooks, and scripts, so copying only `brrr-mode/SKILL.md` produces an incomplete workflow.

## Use the checkout directly

This works when the current Codex surface can read the checkout, even before skill discovery is configured:

```text
Read /absolute/path/clanker-goes-brrr/skills/brrr-mode/SKILL.md and use it to add a --json flag to this command. Preserve the existing text output and verify both forms.
```

Use the real absolute path. Codex follows the relative links from the source bundle. Reading a file does not register it as an installed skill.

## Make skills discoverable

Codex CLI and IDE skill discovery uses `.agents/skills` for repository skills and `~/.agents/skills` for user skills. The [official skills documentation](https://learn.chatgpt.com/docs/build-skills) supports symlinked skill folders. From the target project's root, link the entry points to a complete checkout. The loop includes the lightweight discovery companion for ordinary engineering requests. Omit `brrr-discover` from the list if you only want it through explicit brrr-mode tasks.

```bash
brrr_bundle='/absolute/path/clanker-goes-brrr'
for brrr_skill in brrr-mode brrr-discover brrr-help setup-pstack; do
  brrr_link=".agents/skills/$brrr_skill"
  if [ -e "$brrr_link" ] || [ -L "$brrr_link" ]; then
    printf 'Keeping existing path: %s\n' "$brrr_link"
  elif [ ! -f "$brrr_bundle/skills/$brrr_skill/SKILL.md" ]; then
    printf 'Missing source skill: %s\n' "$brrr_skill" >&2
  else
    mkdir -p .agents/skills &&
      ln -s "$brrr_bundle/skills/$brrr_skill" "$brrr_link"
  fi
done
```

Use a real absolute checkout path. The loop preserves existing files, directories, and symlinks, including dangling links; inspect an existing entry before replacing it. It also checks that the source skill exists before linking. Link additional skill folders the same way when you want to invoke them directly. Resolve each selected skill to its canonical real checkout path before following its relative resources.

Once discovery lists the skill, invoke it with `$brrr-mode` or select it through `/skills`. For another Codex surface, use its offered skill picker or the direct path approach above. Verify discovery before relying on a shorthand.

## Use discovery on ordinary requests

The full workflow remains explicit. It can read the [discovery companion](../../skills/brrr-discover/SKILL.md) from the same checkout without adding a separate link. The project link above or the full bundle makes the companion available independently. Only the companion uses the new trigger. Existing invocation policies are unchanged.

Try an ordinary request such as “We keep typing the report totals into a second tool. Improve the export.” The helper is eligible for [implicit selection](https://learn.chatgpt.com/docs/build-skills#optional-metadata) from its description. A signal buried in a file might only appear during implementation. For those projects, add the following short cue to the applicable project instructions if desired. Keep existing guidance. Use the actual path to the checkout or a working project link.

```text
For an open engineering choice, or when a repair leaves someone repeating work, read .agents/skills/brrr-discover/SKILL.md once. Follow one real use past success. Keep settled work and the requested output intact.
```

Check the link from that project's root. If using a full checkout directly, replace the path with its absolute `skills/brrr-discover/SKILL.md` path. A direct `$brrr-discover` request also works where listed. Selection depends on the active surface. A correct answer alone does not establish that the helper ran.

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
$brrr-mode add a --json flag to this command. text output stays byte-identical. verify both against the sample project.
```

A successful first run ends with the change, observed verification results, and any remaining limitation. It should not end with a plan and an offer to start implementing.

## Keep the cost proportionate

Use one worker for straightforward work. Add parallel workers for independent scopes or fresh review that reduces a concrete risk. Inherit the active model unless you have explicitly chosen a supported alternative. Once the requested behavior and required project checks pass, further testing needs a reason.

Next: [Route work through brrr-mode](02-brrr-mode.md).
