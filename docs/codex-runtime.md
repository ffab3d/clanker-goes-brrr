# Codex runtime contract

This fork targets Codex. The live session's tools, instructions, and permissions determine what can run. Check a capability when the task needs it; do not make every task perform a setup survey.

## Native integration

Codex discovers local skills in `.agents/skills` along the repository path and in `~/.agents/skills`. It supports symlinked skill directories. Invoke with `$poteto-mode` or select through `/skills`. Optional `agents/openai.yaml` can set `policy.allow_implicit_invocation: false` for an explicitly selected workflow. Keep this bundle together so sibling skill and script paths resolve. See [Build skills](https://developers.openai.com/codex/skills).

Keep repository conventions in a small `AGENTS.md`. Codex combines global and scoped project instructions, with nearer guidance taking precedence; the combined project guidance has a default size limit. Avoid copying this whole workflow into always-loaded instructions. See [AGENTS.md discovery](https://developers.openai.com/codex/guides/agents-md).

Use available Codex subagent tools for bounded, independent work. Unconfigured model and reasoning settings inherit from the parent. A Markdown role brief in this repository is context for a worker, not a declaration that a registered agent type exists. See [Subagents](https://developers.openai.com/codex/multi-agent).

## Execution boundaries

Tool availability, command networking, authentication, and approvals vary by session. A connected GitHub tool can be available while shell networking is restricted. Permission failures are not missing dependencies. Do not change sandbox or approval configuration to evade a denial. Finish permitted preparation and report the exact blocker. See [Agent approvals and security](https://learn.chatgpt.com/docs/agent-approvals-security).

Use the connected GitHub tools or an already authenticated `gh` CLI. The bundled `watch-pr` helper requires Bun and `gh`; when unavailable, read PR state through the connector. Report observations from the current head. Creating an agent, starting a watcher, or requesting auto-merge does not establish completion.

For a long-running command, retain its process/session handle and collect its result. For work that must outlive the current turn, use an available scheduling or automation facility only within the user's authorization. A skill cannot keep a session alive by declaring a loop. The CLI supports scripted execution and session resume; an external scheduler is a separate capability. See [Non-interactive mode](https://developers.openai.com/codex/noninteractive).

## What this fork optimizes

OpenAI's [current prompting guidance](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra) identifies early stopping, unnecessary testing from old prompts, and bloated mandatory skill reads as risks. This fork responds with an observable completion condition, focused checks, and a small router that loads details only when needed.

The remaining protections are workflow choices: preserve the user's authorization across turns, checkpoint material decisions, reconcile resumed state with the actual artifact, give parallel writers clear ownership, and require evidence for success claims. They do not imply that Codex lacks compaction, session persistence, or delegation.
