# Upstream sources

- The pstack source bundle, including `poteto-mode`, was imported from [cursor/plugins](https://github.com/cursor/plugins/tree/69cc6836c79e0fe9ec02748f638d76b2caf0f554/pstack) at commit `69cc6836c79e0fe9ec02748f638d76b2caf0f554`. Its MIT notice is preserved in [LICENSE](LICENSE).
- The `deslop`, `control-cli`, and `control-ui` skills were imported from [cursor-team-kit](https://github.com/cursor/plugins/tree/69cc6836c79e0fe9ec02748f638d76b2caf0f554/cursor-team-kit) at the same commit. Its MIT notice is preserved in [LICENSE.cursor-team-kit](LICENSE.cursor-team-kit).

## Adaptation in this repository

`ffab3d/clanker-goes-brrr` adapts that source for Codex. The upstream `poteto-mode` is named `brrr-mode` in this fork, with `brrr-help` and `brrr-agent` as its companion help skill and delegate brief. The fork retains the engineering workflows, principles, supporting tools, and provenance while replacing harness-specific invocation, delegation, setup, and persistence instructions.

Installation guides and adapters for other harnesses, vendor-specific model rosters, the original harness manifest, and the unrelated automation pack are outside this fork's scope. The guide and entry points describe this fork's behavior. They do not claim that upstream remains byte-for-byte identical or that this repository is authored by the upstream maintainers.

The root `plugin.json` uses the portable Agent Plugins format with this fork's identity. The upstream authorship and source revision remain recorded above and in the preserved notices.

Prompt guidance targets GPT-6.3 Astra, GPT-6 Luna, and GPT-6.1 Terra. The [model-tuning reference](skills/brrr-mode/references/model-tuning.md) records official sources and the fork's focused adaptations; the [validation record](docs/prompt-validation.md) distinguishes observed smoke-check results from broader claims.
