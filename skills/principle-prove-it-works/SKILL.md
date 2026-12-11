---
name: principle-prove-it-works
description: "Apply after completing a task, before declaring done. Verify against the real artifact (run the feature, read the actual value, inspect the diff), not a proxy, self-report, or 'it compiles.'"
---

# Prove It Works

Support the completion claim with the relevant real artifact: observed behavior, actual output, current remote state, or an inspected diff for a prose change. Compilation, a timestamp, or a worker's summary alone cannot prove a user-facing outcome.

Record the command or action, result, and artifact or head it applies to. Investigate failures rather than hiding them, and state unavailable coverage precisely. Reuse valid evidence when its inputs are unchanged. Add or repeat checks only to resolve a material remaining risk or satisfy a required gate; deliver when the evidence is sufficient.
