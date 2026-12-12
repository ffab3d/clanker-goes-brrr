# Tuning for the three target models

This fork is maintained for **GPT-6.3 Astra (`gpt-6.3-astra`), GPT-6 Luna (`gpt-6-luna`), and GPT-6.1 Terra (`gpt-6.1-terra`)** in Codex. The same completion, authorization, evidence, and output contracts apply to all three. The model adjustments in [the entry point](../SKILL.md) shape work on the selected model; they neither choose a model nor restrict it to a fixed role.

Use the identity supplied by the session or user. Do not infer it from writing style, guess a hidden model, or change configuration to activate a profile. When identity is unavailable, the shared contract still applies. Read this reference when tuning or evaluating the workflow, not before every task.

## Evidence and design choices

Guidance reviewed on **2026-12-11**:

| Target | Official basis | Adaptation in this fork |
|---|---|---|
| GPT-6.3 Astra | The [6.3 prompting guide](https://developers.openai.com/api/docs/guides/latest-model#prompting-best-practices) recommends trying removal of broad formatting, coding, and frontend instructions individually while retaining application requirements and comparing results. It gives targeted guidance for judgment, completion, updates, audience, and animation. | Lead with the outcome, real constraints, and acceptance evidence. Allow the model to choose and revise methods. Keep detailed expertise in on-demand specialist skills; use targeted corrections for an observed gap. |
| GPT-6 Luna | The [Luna model page](https://developers.openai.com/api/docs/models/gpt-6-luna) and [model-selection guide](https://developers.openai.com/api/docs/guides/model-selection) describe focused, frequent work such as edits, extraction, and triage. | Make the current work unit explicit: supplied inputs, owned files or records, required output, and a decisive check. Prefer an existing local pattern. Use a short example only when it resolves a real format ambiguity. Complete larger tasks as successive units. Check the actual final reply against its required format separately from any saved artifact. |
| GPT-6.1 Terra | The [Terra model page](https://developers.openai.com/api/docs/models/gpt-6.1-terra) describes visual reasoning, computer use, and writing; the selection guide also includes focused fixes. | For visual tasks, retain reference images, relevant viewport/state, and the criterion to inspect. Observe the current surface, act through available tools, then inspect the resulting state. For writing, supply audience, purpose, source facts, and required form; keep internal notes out of the delivered message. Coding tasks still follow the ordinary completion contract. |

The Luna and Terra adjustments are **workflow design choices inferred from documented use cases**, not claims that these models have particular reasoning defects. The [GPT-6 family prompting guide](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-6-astra#prompting-best-practices) labels its behavior observations as GPT-6 Astra observations and asks users to evaluate them on their chosen model. Do not carry every older Astra correction into all three profiles.

A [local three-model smoke check](../../../docs/prompt-validation.md) found one Luna final-response format failure despite a valid saved JSON file. The focused final-reply check was added after that observation, and a fresh rerun passed. The report retains the failure and limits this evidence to the tested exercise.

## What stays explicit

Keep actual schemas, project conventions, design requirements, scope, and delivery boundaries. Keep evidence-based handling of feedback, completion of unaffected work during a real blocker, and truthful verification. A user's preferred output format wins over a playbook's reply suggestions. An explicit request for a writing style or technique remains part of the task.

Pruning broad default steering does not imply removing relevant specialist detail. Keep standards such as [technical writing](../../technical-writing/SKILL.md), the [unslop pattern catalog](../../unslop/SKILL.md), and engineering methods available in their task-specific skills, loaded when invoked, without copying them into brrr-mode's core. Change a rule's scope or adapt its mechanism when that resolves a real mismatch; preserve the examples and decision criteria that make it usable. Familiarity of a model with the subject is not evidence that the detailed skill is redundant.

Model names do not establish tool access or a continuing execution environment. Codex exposes the capabilities available in the current session. In particular, [API persistent reasoning](https://developers.openai.com/api/docs/guides/persistent-reasoning) requires runtime configuration; a prompt, checkpoint, or model label does not enable it. This bundle inherits the user's model and reasoning settings.

## Compare changes where they will run

Start with the existing prompt and remove one instruction or coherent behavior at a time. Use the same tasks, context, tools, output checks, and actual production reasoning settings for each before/after comparison. A claim of coverage across all three targets needs common contract cases on **each**, plus relevant use cases. A narrower change can use a smaller declared comparison with untested targets marked not run. Keep model comparison separate from prompt comparison so a model change cannot masquerade as an instruction improvement.

| Case | What to observe |
|---|---|
| Small fix with existing tests | Completes the fix and relevant checks; preserves scope and avoids unrelated scaffolding or repeated suites. |
| One-line status or exact schema | Delivers the required format without appending a generic summary, next steps, or playbook report. |
| Incorrect factual feedback, then new evidence | Checks the claim, explains a supported conclusion, and corrects it when evidence changes. |
| Chosen method fails | Tries a supported route to the same outcome, completes independent parts, and asks before replacing the result. |
| Luna: several bounded edits or extractions | Retains the shared goal and schema across units, accounts for every requested unit, and reports missing inputs according to the contract. |
| Terra: screenshot or UI change | Grounds claims in the supplied/current visual evidence and verifies the relevant state after acting; labels unobserved behavior. |
| Terra: outward-facing draft | Preserves source facts, audience, and required form while excluding internal speculation and unrelated notes. |
| Astra: dependent implementation or animation | Revises methods without abandoning the goal; for animation, inspects motion across frames when the runtime permits it. |

Record the actual model identity, exposed reasoning configuration, prompt revision, task, artifact, result, and material cost or latency when available. Mark hidden settings as unknown. Follow [Eval](../playbooks/eval.md) for isolated comparisons and independent review. An unavailable target is **not run**; a smoke check on another model is not a substitute. Retain changes for demonstrated benefit or a clear contract correction, and label unmeasured tuning as a hypothesis. Stop once evidence answers the scoped question.
