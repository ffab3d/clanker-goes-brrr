# Working on this repository

This repository provides brrr-mode and its supporting skills, adapted from pstack for Codex. Keep runtime instructions grounded in current Codex capabilities. Preserve upstream license notices and source provenance in `UPSTREAMS.md`.

- Keep `skills/brrr-mode/SKILL.md` a small router. Put task-specific detail in its playbooks or references and load it only when needed.
- Inherit the user's model configuration. Do not add vendor/model presets, foreign-harness tool arguments, or invented registered agent types.
- Preserve existing user authorization. Complete requested work through appropriate verification; do not add redundant permission, planning, testing, or review gates.
- Describe a missing tool or permission honestly. A skill cannot grant access, bypass a denial, or keep a session running indefinitely.
- Keep relative skill/resource links valid and use Codex-native skill metadata. A Markdown role brief under `agents/` is read by path.
- For watcher behavior changes, use the relevant tests under `skills/brrr-mode/scripts/watch-pr/`; its full suite uses `bun test watch-pr` from `skills/brrr-mode/scripts`. For prose changes, inspect the diff and affected links instead of running unrelated runtime suites.
- This repository has no production service to deploy. Updating an open PR does not authorize merging it.
