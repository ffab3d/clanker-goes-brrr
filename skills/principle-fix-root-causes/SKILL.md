---
name: principle-fix-root-causes
description: "Use when diagnosing incorrect behavior and choosing where a repair belongs. Distinguish the underlying fault from necessary containment and keep the fix within scope."
---

# Fix Root Causes

Trace the observed failure to the decision or missing behavior that caused it. Use a reproduction, logs, or other available evidence appropriate to the task; state uncertainty when the cause remains unproven.

- If the triggering state is legitimate, handle it according to the contract. If it violates an invariant, investigate what produced it. A guard, retry, or fallback may still be necessary containment; assess it separately from the underlying repair.
- Inspect relevant callers and shared code to determine the repair's impact. Change related occurrences needed for a correct, compatible fix. Report independent instances outside the requested scope instead of starting a repository-wide cleanup.
- Consider a diagnostic when a recurring blind spot materially obstructs debugging and a maintained signal would resolve it. A difficult investigation alone does not require new permanent instrumentation.
