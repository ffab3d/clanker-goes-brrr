# Make it yours

Start from repeated evidence about what helps your work. Add a skill or a check when it changes a future decision, and remove instructions whose only effect is extra ceremony.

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
$poteto-mode write a skill for verifying database migrations in this repository.
```

The [Authoring a skill playbook](../../skills/poteto-mode/playbooks/authoring-a-skill.md) uses the available authoring guidance, validates the skill's structure and resource paths, and exercises executable helpers. Keep the entry point short and put detailed procedures in linked resources.

Two specialized generators already exist: [`create-verification-skill`](../../skills/create-verification-skill/SKILL.md) for app behavior and [`create-formal-verification-skill`](../../skills/create-formal-verification-skill/SKILL.md) for a property checked by a suitable verifier. Their maintenance skills keep the instructions aligned with code changes.

For a substantial behavioral revision, use the [Eval playbook](../../skills/poteto-mode/playbooks/eval.md) with a realistic task and a clean starting context. Give workers the task and artifacts, not the expected answer or your diagnosis. Judge observed work and evidence rather than claims of instruction-following.

## Keep the change reviewable

Keep a workflow correction separate from unrelated product changes. Explain the behavior it should improve, what was exercised, and the limits of that evidence. Use [`technical-writing`](../../skills/technical-writing/SKILL.md) when the explanation itself needs attention.

Next: [Recipes and pitfalls](10-recipes-and-pitfalls.md).
