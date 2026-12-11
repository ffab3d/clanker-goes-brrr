# Make it yours

Start from the existing prompt and observed results. Treat redundant broad instructions as candidates for removal, one change at a time. Preserve application contracts, the user's requirements, and specialist methods that serve the task. Keep detail in the relevant skill instead of loading it into every prompt. The [runtime contract](../codex-runtime.md#prompt-calibration) records the prompting guidance and the limits of this adaptation.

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

For each recurring mistake, compare the available enforcement levels:

1. Change ownership or the data structure so the mistake cannot be expressed.
2. Reject it at a type boundary or with a lint/check whose error explains the fix.
3. Catch the observable failure with a behavior test.
4. Keep a written rule where the decision requires context or judgment.

Group related incidents, cite the examples, and show that a new check catches a real prior mistake. Record what enforces each rule and why a stronger intervention would be inappropriate. This makes the fix reviewable without assuming every correction deserves a new lint or architectural rewrite.

[`no-prose`](../../skills/no-prose/SKILL.md) approaches the same problem from existing instructions. Inventory the claims, separate enforceable rules from judgment, and prove that a proposed replacement actually covers the rule before deleting it. For remaining behavioral guidance, compare existing, reduced, and removed variants on the tasks that use it, with a declared decision rule and independent scoring. Keep useful or uncertain guidance when the comparison is unavailable or inconclusive. A trivial wording fix does not require an expensive trial, but a large deletion is not a trivial wording fix.

## Write to a specialist standard

```text
$technical-writing review this setup guide. keep it a task-oriented how-to, check the prerequisites and success signals, and remove ambiguous instructions.
```

The skill retains Diátaxis document purposes, Google developer style, STE instruction clarity, and Global English ambiguity checks. Use [unslop](../../skills/unslop/SKILL.md) when the task is to remove concrete prose patterns such as stock transitions, vague attributions, or repeated conclusions. These are detailed specialist tools; the model's default writing ability is not a reason to discard their criteria.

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
