# Codex runtime contract

This fork targets **GPT-6.3 Astra, GPT-6 Luna, and GPT-6.1 Terra in Codex**. The live session's tools, instructions, and permissions determine what can run. Check a capability when the task needs it; do not make every task perform a setup survey.

## Native integration

Codex discovers local skills in `.agents/skills` along the repository path and in `~/.agents/skills`. It supports symlinked skill directories. Invoke with `$brrr-mode` or select through `/skills`. Optional `agents/openai.yaml` can set `policy.allow_implicit_invocation: false` for an explicitly selected workflow. Keep this bundle together so sibling skill and script paths resolve. See [Build skills](https://developers.openai.com/codex/skills).

Keep repository conventions in a small `AGENTS.md`. Codex combines global and scoped project instructions, with nearer guidance taking precedence; the combined project guidance has a default size limit. Avoid copying this whole workflow into always-loaded instructions. See [AGENTS.md discovery](https://developers.openai.com/codex/guides/agents-md).

Use available Codex subagent tools for bounded, independent work. Unconfigured model and reasoning settings inherit from the parent. A Markdown role brief in this repository is context for a worker, not a declaration that a registered agent type exists. See [Subagents](https://developers.openai.com/codex/multi-agent).

## Execution boundaries

Tool availability, command networking, authentication, and approvals vary by session. A connected GitHub tool can be available while shell networking is restricted. Permission failures are not missing dependencies. Do not change sandbox or approval configuration to evade a denial. Finish permitted preparation and report the exact blocker. See [Agent approvals and security](https://learn.chatgpt.com/docs/agent-approvals-security).

Use the connected GitHub tools or an already authenticated `gh` CLI. The bundled `watch-pr` helper requires Bun and `gh`; when unavailable, read PR state through the connector. Report observations from the current head. Creating an agent, starting a watcher, or requesting auto-merge does not establish completion.

For a long-running command, retain its process/session handle and collect its result. For work that must outlive the current turn, use an available scheduling or automation facility only within the user's authorization. A skill cannot keep a session alive by declaring a loop. The CLI supports scripted execution and session resume; an external scheduler is a separate capability. See [Non-interactive mode](https://developers.openai.com/codex/noninteractive).

API reasoning persistence requires supported host configuration. A skill instruction or task checkpoint does not enable it, extend a session's lifetime, or establish that a Codex surface exposes the API feature. Use the actual runtime's capabilities and preserve a checkpoint when useful. See [Persistent reasoning](https://developers.openai.com/api/docs/guides/persistent-reasoning).

## Prompt calibration

Guidance reviewed on **2026-12-11**. OpenAI's [GPT-6.3 prompting guidance](https://developers.openai.com/api/docs/guides/latest-model#prompting-best-practices) recommends starting with the existing prompt, removing broad formatting, coding, and frontend instructions individually, and comparing the same tasks at production reasoning settings. Preserve repository conventions, design requirements, and output formats that the application depends on.

For this three-model mix, keep Astra's goals and constraints lean, give Luna explicit inputs, scope, outputs, and checks for successive work units, and ground Terra's visual or writing tasks in references or audience requirements. The [model-tuning reference](../skills/brrr-mode/references/model-tuning.md) connects these adaptations to official guidance and supplies cases to evaluate them. The Luna and Terra adaptations are engineering choices derived from documented use cases, with the shared completion contract preserved.

The [GPT-6 family guide](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-6-astra#prompting-best-practices) labels its behavioral examples as GPT-6 Astra observations and calls for evaluation on the chosen model and workload. Apply useful targeted guidance to Luna and Terra through the profiles above, without treating every older Astra observation as a demonstrated property of those models.

Our design choices are a small router, explicit completion checks, scoped delegation, and checkpoints that are reconciled with current artifacts. Use targeted instructions when an observed gap requires them: independent judgment on criticism, completion despite a replaceable implementation obstacle, useful progress updates, or audience-appropriate writing. Retain the user's actual requirements and the runtime's boundaries. None of these choices implies that Codex lacks compaction, session persistence, or delegation.

The small router keeps specialist guidance available on demand. Preserve the methods, examples, standards, and failure checks in the selected skill. A detailed writing standard or debugging procedure has a specific purpose; do not remove it merely because it is detailed or because the selected model may already know the subject. Evaluate a proposed deletion on tasks that actually use that guidance.

For a prompt or skill comparison, keep the model, reasoning settings, tools, relevant context, and acceptance checks fixed unless one is the declared variable. Assess each target separately; a result on Astra does not establish the effect on Luna or Terra. Record actual configuration and unrun targets. The [evaluation guide](guide/09-make-it-yours.md#author-and-test-a-focused-skill) describes the local workflow; source review or a small smoke check does not establish a model-wide improvement.
