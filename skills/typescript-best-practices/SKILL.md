---
name: typescript-best-practices
description: "Use for TypeScript type or API design questions involving narrowing, invariants, inference, or ambiguous signatures. Apply the relevant technique within existing repository conventions."
---

# TypeScript best practices

Start with the specific type or API problem in the requested change. Preserve public contracts, the repository's conventions, and its supported TypeScript version. Choose the techniques that resolve that problem.

| Technique | When it helps |
|------|---------|
| Discriminated unions | Variants have different required data or mutually exclusive states. Follow the existing discriminant convention; optional fields remain appropriate for independent values. |
| Branded types | Mixing semantically different primitives is a plausible source of bugs. Use the repository's brand convention and establish the invariant at construction. |
| Collection invariants | A function requires a nonempty collection or fixed grouping. A tuple can express that contract; keep ordinary arrays or an optional result when empty input is legitimate. Mutable aliases can still invalidate a runtime invariant. |
| Boundary validation | Treat unvalidated input as `unknown` where practical. Reuse an existing parser or schema, or write a guard that verifies the claim. Keep checks for guarantees that can change after parsing. |
| Narrowing and assertions | Use the narrowing operation that matches the data. A type assertion does not validate runtime input; reserve it for a justified invariant or toolchain limitation and keep its scope small. `as const` serves a different purpose. |
| Exhaustiveness | The code owns a closed union and must handle every variant. Use the repository's exhaustiveness pattern; preserve required handling of unknown external variants. |
| `satisfies` | Check an expression against a type while retaining its useful inferred shape. This is a compile-time check, with contextual typing, rather than runtime validation. |
| Derived types | A schema or existing type owns the same contract. Use inference or utility types when they avoid drift; declare a separate interface when it intentionally defines a different boundary. |
| Argument shape | Named options clarify a confusing signature. Preserve established positional APIs and compatibility unless changing the interface is part of the task. |

Use the repository's existing test and logging conventions for the behavior being changed. TypeScript alone does not require a new test strategy, logger, or prerequisite skill.

For syntax examples, consult the relevant section of [patterns.md](references/patterns.md) and apply it to the actual contract.
