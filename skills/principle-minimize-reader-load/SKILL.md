---
name: principle-minimize-reader-load
description: "Use when a concrete readability problem makes data flow, state ownership, or a call path hard to follow. Evaluate whether indirection and mutable state help the reader."
---

# Minimize Reader Load

Start with the question a reader needs to answer: where a value comes from, what can change it, or which code owns a decision. Inspect the relevant path before changing its structure.

- Consider inlining a forwarding wrapper when it obscures the path without providing a useful name, contract, dependency boundary, or test seam. Caller count alone does not determine its value.
- Keep mutable state close to its owner when that makes updates easier to trace. Derive values when doing so removes synchronization work, while preserving required caching and lifecycle behavior.
- Give important invariants a clear home and make their consumers understandable in context. Follow the repository's naming and abstraction conventions.

Judge the change by whether the relevant behavior is easier to explain and trace. Keep the refactor within the requested scope.
