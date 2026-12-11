---
name: principle-encode-lessons-in-structure
description: "Use when a recurring, material failure suggests a missing invariant, unclear contract, or fragile routine. Evaluate whether a small structural fix would prevent recurrence."
---

# Encode Lessons in Structure

Identify what caused the recurrence and whether the same invariant applies across the affected cases. When a rule can be enforced reliably, encode it where the mistake is made rather than relying on another reminder.

- Match the mechanism to the failure: a type for an invalid state, a schema or runtime check for untrusted input, metadata for an invocation policy, a lint for a syntactic rule, or a rerunnable script for a fragile procedure. Reuse an existing mechanism before adding one, and keep the change within the task's scope.
- If a structural fix now guarantees the rule, remove redundant operational reminders. Keep a short explanation of the rationale or boundary when future maintainers need it; enforcement and explanation serve different purposes.
- If the lesson requires judgment, state the decision criterion where it is used and include an example of the failure mode. Repetition may instead expose differing contexts or an unclear requirement, so do not turn one context's preference into a universal rule.
- Handle an isolated correction in the work itself. Add persistent guidance or automation only when there is a concrete future use; completing a task does not require a new rule, script, or skill.
