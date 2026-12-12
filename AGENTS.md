# Working on this repository

This repository provides brrr-mode and its supporting skills, adapted from pstack for Codex. Keep runtime instructions grounded in current Codex capabilities. Preserve upstream license notices and source provenance in `UPSTREAMS.md`.

- Keep `skills/brrr-mode/SKILL.md` a small router. Put task-specific detail in its playbooks or references and load it only when needed.
- Target GPT-6.3 Astra, GPT-6 Luna, and GPT-6.1 Terra while inheriting the user's model configuration. Keep model adjustments focused and evidence-based; do not add automatic model switching, foreign-harness tool arguments, or invented registered agent types.
- Preserve application contracts, explicit user preferences, and the concrete techniques, examples, and decision criteria in specialist skills. Keep that detail available on demand; a smaller default prompt is not a reason to flatten the skills it routes to. Adapt harness assumptions separately from subject-matter guidance.
- Treat removal of useful instructions as a change to evaluate, not an automatic model upgrade. Compare instruction changes at fixed model, reasoning, context, and tool settings; distinguish source review and smoke checks from measured results on each target model.
- Preserve existing user authorization. Complete requested work through appropriate verification; do not add redundant permission, planning, testing, or review gates.
- Describe a missing tool or permission honestly. A skill cannot grant access, bypass a denial, or keep a session running indefinitely.
- Keep relative skill/resource links valid and use Codex-native skill metadata. A Markdown role brief under `agents/` is read by path.
- For watcher behavior changes, use the relevant tests under `skills/brrr-mode/scripts/watch-pr/`; its full suite uses `bun test watch-pr` from `skills/brrr-mode/scripts`. For prose changes, inspect the diff and affected links instead of running unrelated runtime suites.
- This repository has no production service to deploy. Updating an open PR does not authorize merging it.
