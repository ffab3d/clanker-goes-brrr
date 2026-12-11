---
name: principle-boundary-discipline
description: "Use when deciding where validation, error handling, or framework adapters belong. Trace which boundary establishes an invariant and whether later operations preserve it."
---

# Boundary Discipline

Identify where data enters the system, what guarantees the caller needs, and how those guarantees are established. Parse external data into an appropriate model using the repository's existing validation conventions. Preserve transport types when they are part of the intended public contract.

- Remove repeated validation only when the earlier check proves the same invariant for every relevant caller and intervening operations preserve it. Static types alone do not prove that runtime inputs, shared state, or persisted data remain valid.
- Keep internal guards that enforce a distinct invariant, contain a failure, or protect against mutation and concurrency. Check the guard's purpose before treating it as redundant.
- Extract pure logic when doing so clarifies a substantive rule or separates a difficult dependency in the requested change. Preserve a clear local implementation when extraction would only add indirection.
