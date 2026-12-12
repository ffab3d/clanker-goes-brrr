---
name: brrr-help
description: Explain this Codex-first brrr bundle, help choose a skill or playbook, and troubleshoot setup or workflow questions. Use when the user explicitly asks for brrr-help.
---

# Brrr help

Answer the question, give a useful prompt when needed, and link the source you read. A help question gets help. An instruction to perform engineering work routes to [brrr-mode](../brrr-mode/SKILL.md) and starts that work.

Read the relevant source before describing its behavior. Use the current checkout's version. For user-facing links, use an accessible local file or this fork's GitHub file at the known ref; do not link upstream behavior as though it describes this port.

## Setup and invocation

Read [setup](../../docs/guide/01-setup.md) for bundle layout, discovery, and explicit invocation. Read [runtime guidance](../../docs/codex-runtime.md) when the answer depends on current Codex capabilities. Keep the bundle together and resolve its real path before following sibling resources.

The local CLI/IDE shorthand is `$brrr-mode`, or a skill selected through `/skills`. Other Codex surfaces use their available skill picker. If discovery is unavailable but the source is readable, give the absolute path to `skills/brrr-mode/SKILL.md`. Do not claim a skill is installed merely because its file was read.

[setup-pstack](../setup-pstack/SKILL.md) checks project instructions, tools, and verification. This bundle targets GPT-6.3 Astra, GPT-6 Luna, and GPT-6.1 Terra. Workers inherit the user's configured model; [model tuning](../brrr-mode/references/model-tuning.md) explains the focused guidance and how to evaluate it.

Check only the state that changes the answer. Missing app verification may justify [create-verification-skill](../create-verification-skill/SKILL.md); an expensive concurrency property may justify [create-formal-verification-skill](../create-formal-verification-skill/SKILL.md). Avoid turning a small question into a setup interview.

## Pick a workflow

Default to `brrr-mode` for an implementation request. Name a supporting skill when its distinct outcome fits the question.

| Need | Source |
|---|---|
| Clarify the requested outcome | [in-your-own-words](../in-your-own-words/SKILL.md) |
| Improve the prompt or identify the right concept | [sharpen](../sharpen/SKILL.md), [reframe](../reframe/SKILL.md) |
| Explain current behavior, history, or a tradeoff | [how](../how/SKILL.md), [why](../why/SKILL.md), [teach](../teach/SKILL.md) |
| Recover available prior context | [recall](../recall/SKILL.md) |
| Summarize progress in this conversation | [ketchup](../ketchup/SKILL.md), [ketchup-video](../ketchup-video/SKILL.md) |
| Find a better way when a caller still does work after success | [brrr-discover](../brrr-discover/SKILL.md) |
| Settle ownership and interfaces | [architect](../architect/SKILL.md) |
| Compare attempts at the same brief | [arena](../arena/SKILL.md) |
| Cover independent scopes | [swarm](../swarm/SKILL.md) |
| Review a concrete diff or its wider effects | [interrogate](../interrogate/SKILL.md), [blast-radius](../blast-radius/SKILL.md) |
| Reproduce through a cheap test | [tdd](../tdd/SKILL.md) |
| Apply TypeScript discipline | [typescript-best-practices](../typescript-best-practices/SKILL.md) |
| Drive CLI or UI behavior | [control-cli](../control-cli/SKILL.md), [control-ui](../control-ui/SKILL.md) |
| Clean code, comments, or prose | [deslop](../deslop/SKILL.md), [no-comments](../no-comments/SKILL.md), [unslop](../unslop/SKILL.md) |
| Write a document or explain in plain words | [technical-writing](../technical-writing/SKILL.md), [bro](../bro/SKILL.md) |
| Build or maintain an app verification path | [create-verification-skill](../create-verification-skill/SKILL.md), [maintain-verification-skill](../maintain-verification-skill/SKILL.md) |
| Check or maintain a formal property | [create-formal-verification-skill](../create-formal-verification-skill/SKILL.md), [maintain-formal-verification-skill](../maintain-formal-verification-skill/SKILL.md) |
| Visualize a model or proof | [statechart](../statechart/SKILL.md) |
| Vet a measured result | [benchmark-checklist](../benchmark-checklist/SKILL.md) |
| Execute cross-cutting work | [figure-it-out](../figure-it-out/SKILL.md) |
| Keep or audit a decision trail | [show-me-your-work](../show-me-your-work/SKILL.md) |
| Capture working preferences or a lesson | [automate-me](../automate-me/SKILL.md), [reflect](../reflect/SKILL.md) |
| Fix repeated mistakes or excessive instructions | [correct](../correct/SKILL.md), [no-prose](../no-prose/SKILL.md) |

For an unlisted skill, read its description and route by the actual task.

Playbooks are resources inside `brrr-mode`. “Check this PR” selects Babysit for status; “land the stack” selects Shipping for authorized delivery. “Take over this branch” selects Session pickup. “Prepare PRs, don't merge” selects Autopilot-stack. The [entry point](../brrr-mode/SKILL.md) owns the full routing table.

A request for a plan can stop at the plan. A request to build should continue through implementation and verification. [Prompting](references/prompting.md) and [recipes](references/recipes.md) give examples.

## Troubleshoot a run

| Symptom | Corrective action |
|---|---|
| A skill is missing from discovery | Check the actual source path and supported skill location; use the full path if readable. |
| Work stops after a plan | Reaffirm the original finish condition and continue authorized execution. |
| Context or decisions are lost | Read the checkpoint, inspect current state, and resume the next incomplete step. |
| The agent asks again for an answered decision | Carry forward the user's existing scope and authorization. |
| Workers overwrite files | Assign disjoint scopes or separate worktrees and one integration owner. |
| The result claims more than the checks prove | Require the actual command, interaction, or artifact, and label verification gaps. |
| The task consumes time without progress | Check the premise, shrink the next experiment, and stop expanding checks without a reason. |
| A run promises future work | Verify that a real scheduler or persistent runner was configured; otherwise preserve a checkpoint. |

A capability gap is not a reason to fabricate a passing check or an independent reviewer. A required approval is not removed by the instruction to keep going.

## Respond

Lead with the answer. Give at most one adapted example prompt unless the user asks for a full map. Link the relevant source. Ask a question only when the missing information would materially change the answer and cannot be obtained from the available context.
