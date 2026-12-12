# Imported mirror assets

These seven files are preserved unchanged from the `backnotprop/pstack` snapshot at commit [`67d4f267d4a4c346d75fdfea0a00d278f00f7fbd`](https://github.com/backnotprop/pstack/tree/67d4f267d4a4c346d75fdfea0a00d278f00f7fbd/mirror-assets), imported into this repository by main commit [`51887e6082c91f8650b8704685f107a8e2ddcb7c1dde89cb5a6e662cdbc2fbda`](https://github.com/ffab3d/clanker-goes-brrr/commit/51887e6082c91f8650b8704685f107a8e2ddcb7c1dde89cb5a6e662cdbc2fbda). They retain the source mirror's artwork and policy-generation implementation.

| File | Source purpose |
| --- | --- |
| [header-dark.svg](header-dark.svg) | Dark header artwork |
| [header-light.svg](header-light.svg) | Light header artwork |
| [sponsor-inbox-dark.svg](sponsor-inbox-dark.svg) | Dark Inbox sponsor card |
| [sponsor-inbox-light.svg](sponsor-inbox-light.svg) | Light Inbox sponsor card |
| [sponsor-plannotator-dark.svg](sponsor-plannotator-dark.svg) | Dark Plannotator sponsor card |
| [sponsor-plannotator-light.svg](sponsor-plannotator-light.svg) | Light Plannotator sponsor card |
| [codex-policy.py](codex-policy.py) | Source mirror's legacy invocation-policy generator |

## Policy script status

`codex-policy.py` reads `disable-model-invocation: true` from skill frontmatter. It creates native Codex policy files carrying its generated marker, removes those generated files when the legacy mark disappears, and leaves manually maintained files alone. Its `--check` mode checks that generated output, including missing or stale files; it does not validate the policy in manually maintained YAML.

This fork owns its native `skills/<name>/agents/openai.yaml` files directly. The imported script is snapshot material, not the current fork's generator or validator, and it is not a step in the fork maintenance workflow. Its UTF-8 handling and original implementation are retained without making its legacy frontmatter authoritative again.

The artwork's source branding and harness references are also historical snapshot content. See [UPSTREAMS.md](../UPSTREAMS.md) for provenance and [MIRROR.md](../MIRROR.md) for current fork maintenance.
