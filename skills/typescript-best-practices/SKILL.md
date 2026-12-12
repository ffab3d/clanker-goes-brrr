---
name: typescript-best-practices
description: "Use when implementing or reviewing TypeScript types, runtime boundaries, APIs, or framework integration. Includes domain modeling, narrowing, schema reuse, behavioral checks, and operational diagnostics."
---

# TypeScript best practices

Use the techniques relevant to the requested change. Preserve public contracts, the repository's conventions, and its supported TypeScript version. The goal is a model that prevents real mistakes and runtime evidence that checks the behavior types cannot prove.

| Technique | When it helps |
|------|---------|
| Discriminated unions | Variants have different required data or mutually exclusive states. Use a literal discriminant following the existing convention, so a ready state carries its result and an error state carries its error. Optional fields remain appropriate for independent values. |
| Branded types | IDs or units share a primitive representation but must not be interchanged. Use the repository's brand convention and establish the invariant at construction; a verifying predicate or a justified constructor assertion can carry that evidence. |
| Constructive modeling | Express a required nonempty collection as `[T, ...T[]]`, or paired items as `[T, T][]`. A numeric duration still needs its domain validation: `number` admits negatives and nonfinite values. Mutable aliases can invalidate collection guarantees. |
| Simplest total type | Keep `T[]` when empty input has a valid result. When `!`, a cast, or an unexpected-state throw hides partial behavior, decide whether the input needs a stronger precondition or the output should include the missing case. |
| `unknown` at unvalidated boundaries | Require callers to establish the facts they need rather than accessing an `any` shape freely. Account for guarantees already provided by typed clients or parsers. |
| Schema reuse | Reuse an existing runtime schema and infer its type, such as `z.infer`, when it owns the same shape. A small guard can serve a small invariant; a schema example does not require adding a library. |
| Type guards | Verify every fact the predicate promises. An object check plus property presence does not establish the property's type or other required fields. A discriminant check can suffice for an already validated union. |
| Narrowing and assertions | Match the operation to the evidence: a discriminant for variants, `in` for presence, `typeof` or `instanceof` for suitable runtime facts, or a verified predicate. A type assertion performs no runtime validation; keep it local and supported by a real invariant or typing limitation. `as const` serves literal inference. |
| Exhaustiveness | When a closed union must be handled completely, a `never` assignment or the repository's exhaustiveness helper makes omissions a compiler error. Preserve required handling of unknown external variants. |
| `satisfies` | Check an expression against a type while retaining its useful inferred shape. This is a compile-time check, with contextual typing, rather than runtime validation. |
| Boundary adapters | Parse transport values into the model the domain operation needs, and translate its errors at the calling boundary. Reuse guarantees only while they remain valid; preserve defenses against mutation, concurrency, and separate invariants. |
| Derived types | Use `Pick`, `Omit`, `Parameters`, `ReturnType`, `Awaited`, or `typeof` when the source owns the same contract and that coupling avoids drift. A separate interface can intentionally define a stable domain boundary. |
| Argument shape | Named options help with adjacent same-type arguments, ambiguous booleans, or groups of optional settings. Preserve established positional APIs and compatibility unless changing the interface is part of the task. |
| Real integration checks | When correctness depends on framework scheduling, lifecycle, cleanup, or disposal, use the framework's real primitives and relevant leak checks. Exercise an affected UI interaction in a running build when a typecheck cannot settle the claim. Test doubles are useful for controlled dependencies, but cannot prove behavior they replace. |
| Structured diagnostics | Use the existing logger's structured fields to make an operational failure traceable from an ID, state, or error category. Preserve intentional CLI output and the repository's logging contract; the technique does not require replacing every console call or adding a logger. |

Choose verification for the behavior at risk and use the repository's existing tooling. A type-only or local change does not require a new integration harness or a prerequisite skill chain.

For syntax examples, consult the relevant section of [patterns.md](references/patterns.md) and apply it to the actual contract.
