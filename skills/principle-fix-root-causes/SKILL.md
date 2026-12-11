---
name: principle-fix-root-causes
description: "Apply when debugging. Trace the symptom to the first violated contract, inspect the state that produced it, and distinguish a causal repair from necessary containment."
---

# Fix Root Causes

The root cause is the first place the system made a wrong decision or failed to handle a state its contract allows. Repair there rather than only changing the place where the failure surfaced.

- **Establish the symptom.** Reproduce the smallest observable failure when practical, or use the available logs and recorded state. Starting with the bad value, ask which operation produced it and why until the violated contract is clear. When inference stalls, instrument the path and read its actual state.
- **Classify the triggering state.** If it is legitimate, handle it where the contract requires. If it should not exist, find its producer. Guards, retries, swallowed errors, clamped values, and discarded state can conceal the cause by making the symptom disappear. They can also be necessary containment; keep that protection while assessing whether the underlying fault is repaired.
- **Repair the shared cause.** Search relevant callers and analogous paths for the same faulty decision. Fix the occurrences needed for a correct, compatible result, including a shared abstraction when it owns the fault. Report independent instances outside the requested scope instead of starting an unrelated repository-wide cleanup.
- **Expose the deciding fact.** If diagnosis depended on information that operators repeatedly lack, consider the cheapest useful signal: an error category, correlation ID, state transition, or counter. Temporary instrumentation can answer this investigation; permanent diagnostics should address a concrete future need.

State uncertainty when the cause remains unproven, and distinguish a mitigation from a causal fix.
