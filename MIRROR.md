# Maintaining the Codex fork

This repository develops brrr-mode for Codex from the pstack sources recorded in [UPSTREAMS.md](UPSTREAMS.md). It intentionally changes the workflow and instructions for GPT-6.3 Astra, GPT-6 Luna, and GPT-6.1 Terra while inheriting the user's model configuration. Preserve those adaptations, the upstream license notices, and the source revisions when incorporating updates.

## Reviewing an incoming snapshot

1. Identify the incoming source repository and commit, and the source revision previously imported. Compare those source snapshots to isolate the incoming changes. Compare the resulting delta with this fork's current files separately; differences from upstream include intentional fork behavior.
2. Carry relevant fixes and compatible improvements into the working branch. Preserve the `brrr-mode`, `brrr-help`, and `brrr-agent` names, the focused model guidance, application contracts, existing authorization, and local runtime fixes. Adapt a useful change to the Codex workflow when necessary. Installation guides, model rosters, and execution assumptions for other harnesses remain outside this fork's scope.
3. Resolve overlapping edits by examining their behavior. For example, an upstream watcher fix for fork queries or terminal output should retain this fork's approval and merge gates. Replacing the whole source directory would discard those decisions. Check live branch refs when reconciling a PR; a cached PR base can lag the actual target branch.
4. Verify the affected behavior and links at the scope of the change, then record the source and retained adaptations in [UPSTREAMS.md](UPSTREAMS.md) and [SYNC-LOG.md](SYNC-LOG.md). Distinguish checks performed here from results reported by upstream. Keep the update on the requested branch and follow the user's requested delivery scope.

## Codex invocation policy

The canonical invocation settings are the native `skills/<name>/agents/openai.yaml` files. The current bundle retains 58 skills with `policy.allow_implicit_invocation: false`. `control-cli`, `control-ui`, `deslop`, and `setup-pstack` keep implicit invocation available. Preserve these choices when resolving imported metadata or renaming a skill.

The imported mirror's generator derives its settings from legacy `disable-model-invocation` frontmatter, which this fork has replaced with native metadata. Its generated-file markers and policy counts are not the authority for this bundle. See the [snapshot asset notes](mirror-assets/README.md) for the retained script's role.

## Imported history and assets

[SYNC-LOG.md](SYNC-LOG.md) distinguishes this fork's reconciliation entries from the source mirror's historical log. The files under [mirror-assets/](mirror-assets/README.md) preserve source snapshot material. Historical references to other harnesses, earlier models, or `poteto-mode` describe that source; the current workflow is documented by this fork's skills and guides.
