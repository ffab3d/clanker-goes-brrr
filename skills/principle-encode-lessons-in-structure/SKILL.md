---
name: principle-encode-lessons-in-structure
description: "Use when a recurring, material failure suggests a missing invariant, unclear contract, or fragile routine. Evaluate whether a small structural fix would prevent recurrence."
---

# Encode Lessons in Structure

Identify what caused the recurrence and whether the same rule applies across the affected cases. Repetition can indicate a missing constraint, but it can also reflect different contexts or an unclear requirement.

- Prefer an existing type, schema, lint rule, or workflow check when it can enforce the invariant reliably and its maintenance cost is justified. Keep the change within the task's scope.
- When the decision requires judgment, clarify the relevant instruction or example if future readers need it. Preserve explanations that convey why a structural constraint exists.
- Handle an isolated correction in the work itself. Add persistent guidance or automation only when there is a concrete future use; completing a task does not require a new rule, script, or skill.
