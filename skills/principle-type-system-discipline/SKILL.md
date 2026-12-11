---
name: principle-type-system-discipline
description: "Use when a type model or API permits a concrete invalid state, ambiguous value, or unhandled variant. Choose representations that enforce useful domain rules without unnecessary ceremony."
---

# Type System Discipline

Identify the domain rule the type should express and the existing contract it must preserve. Strengthen the model where the compiler can prevent a meaningful mistake without spreading unnecessary complexity to callers.

- Consider a discriminated union when variants have different required data. Preserve optional fields when their independence is part of the domain, and handle unknown variants according to the compatibility contract.
- Consider distinct or branded types when confusing values would cause a plausible error and their construction can establish the intended invariant. Semantic differences alone do not require a brand.
- Validate runtime data where the needed guarantee is first established. Check what existing parsers, schemas, or trusted interfaces already guarantee; retain checks for invariants that types cannot express or preserve.
- Derive from an authoritative schema when the types represent the same contract. Keep a separate domain interface when it intentionally isolates a different responsibility or a stable public API.

For a TypeScript-specific modeling question, the [TypeScript skill](../typescript-best-practices/SKILL.md) contains related techniques.
