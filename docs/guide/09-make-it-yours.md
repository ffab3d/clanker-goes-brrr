# Make it yours

Start from the existing prompt and observed results. Remove redundant broad instructions one at a time before adding more steering. Preserve application contracts and the user's requirements, and keep a change when evidence shows that it helps the actual workload. The [runtime contract](../codex-runtime.md#prompt-calibration) records the prompting guidance behind this approach.

## Draft a personal mode

```text
$automate-me use the examples I supplied to update my working-style skill.
```

[`automate-me`](../../skills/automate-me/SKILL.md) can infer patterns from the current conversation and explicitly available history. It should separate an enduring preference from a one-off instruction. Missing history is a limit to describe, not a reason to search unrelated chats.

For repository skills, use the project's `.agents/skills` convention and preserve an existing skill's location. Personal skill installation depends on the Codex surface and its supported workflow. A source change in this repository is separate from changing someone's installed copy.

## Capture lessons from one session

```text
$reflect capture what made this task slow and propose the smallest useful skill change.
```

[`reflect`](../../skills/reflect/SKILL.md) keeps lessons that would alter future behavior. A proposal request produces a proposal. An explicit request to apply a scoped improvement already authorizes that edit; the skill should not add another approval ritual.

## Fix recurring mistakes in structure

```text
$correct agents keep adding config flags without registering them in the schema.
```

[`correct`](../../skills/correct/SKILL.md) looks for recurring evidence and chooses the strongest proportionate fix: an ownership or data-model change, a type boundary, a lint, or a behavior test. Use prose for judgment that cannot be enforced mechanically.

[`no-prose`](../../skills/no-prose/SKILL.md) approaches the same problem from existing instructions. Keep `AGENTS.md` concise, load task-specific details on demand, and remove rules that merely repeat what the code already enforces. Any evaluation should be sized to the uncertainty; a trivial wording fix does not require an expensive trial.

## Author and test a focused skill

```text
$brrr-mode write a skill for verifying database migrations in this repository.
```

The [Authoring a skill playbook](../../skills/brrr-mode/playbooks/authoring-a-skill.md) uses the available authoring guidance, validates the skill's structure and resource paths, and exercises executable helpers. Keep the entry point short and put detailed procedures in linked resources.

Two specialized generators already exist: [`create-verification-skill`](../../skills/create-verification-skill/SKILL.md) for app behavior and [`create-formal-verification-skill`](../../skills/create-formal-verification-skill/SKILL.md) for a property checked by a suitable verifier. Their maintenance skills keep the instructions aligned with code changes.

For a substantial behavioral revision, use the [Eval playbook](../../skills/brrr-mode/playbooks/eval.md) on the same representative tasks at the model and reasoning settings used in production. This fork's intended targets are GPT-6.3 Astra, GPT-6 Luna, and GPT-6.1 Terra. Use the [shared and model-specific cases](../../skills/brrr-mode/references/model-tuning.md#compare-changes-where-they-will-run) for the coverage being claimed: common completion and format checks, concrete multi-unit work for Luna, visual or audience-specific work for Terra, and flexible methods under lean constraints for Astra.

Record the actual model, settings, tools, relevant context, and acceptance checks; hold them fixed within each before/after comparison. Keep examples and expected outputs needed by the application, while withholding grading material and your proposed diagnosis from independent workers. A comparison on one target does not establish behavior on the other two. Preserve the configured model unless a supported comparison was authorized, and mark unavailable targets as not run.

Check both the requested result and the application contracts. Judge observed artifacts and evidence rather than claims of instruction-following. If the production configuration is unavailable, state that limitation; source review or a smoke check cannot establish the change's production effect. Use enough trials to resolve the decision, without turning a routine wording edit into a benchmark.

## Keep the change reviewable

Keep a workflow correction separate from unrelated product changes. Explain the behavior it should improve, what was exercised, and the limits of that evidence. Use [`technical-writing`](../../skills/technical-writing/SKILL.md) when the explanation itself needs attention.

Next: [Recipes and pitfalls](10-recipes-and-pitfalls.md).
