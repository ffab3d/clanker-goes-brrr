---
name: principle-type-system-discipline
description: "Apply when designing domain types or reviewing function signatures. Use types to reject invalid states, mixed-up semantic values, and missing variants; establish runtime guarantees at the boundary."
---

# Type System Discipline

Make the compiler reject mistakes that the domain already defines: an impossible state combination, an identifier used in place of another kind, or a variant a caller forgot to handle. Start by naming the invariant and the public contract it must preserve.

- **Model valid combinations.** Use a discriminated union when variants require different data, such as loading, ready-with-result, and failed-with-error. Preserve independent optional fields when they are legitimate. For a closed union, use an exhaustiveness check so adding a variant exposes missing handlers; handle unknown external variants according to the compatibility contract.
- **Distinguish semantic primitives.** IDs, units, and coordinates can share a primitive representation while accepting different operations. Use a distinct or branded type when accidental swaps are plausible, and establish its invariant at construction. A UUID-shaped ID does not prove that the entity exists or that access is authorized.
- **Choose the simplest total contract.** An array operation that handles empty input needs no nonempty type. If code relies on `!`, an unchecked cast, or a "should never happen" throw, inspect the assumption: encode a real precondition in the input type or handle the missing case in the result. A stronger annotation does not protect an invariant from later mutation.
- **Parse external data into the model.** JSON, RPC payloads, CLI arguments, config, and stored values need the guarantees their consumers rely on. Reuse trusted parsers and schemas; validate what their contracts leave unproven. Retain checks for changing state and rules that the type system cannot express.
- **Derive from the authority.** Use generated or schema-derived types when they represent the same contract, avoiding parallel shapes that drift. Keep a separate domain interface when it intentionally isolates a different responsibility or stable public API.

Strengthen the representation at the point that owns the rule. Avoid spreading brands or abstractions that add work for callers without preventing a meaningful mistake.

For a TypeScript-specific modeling question, the [TypeScript skill](../typescript-best-practices/SKILL.md) contains related techniques.
