---
name: principle-prove-it-works
description: "Apply after completing a task, before declaring done. Verify against the real artifact (run the feature, read the actual value, inspect the diff), not a proxy, self-report, or 'it compiles.'"
---

# Prove It Works

Support the completion claim with the relevant real artifact: observed behavior, actual output, current remote state, or an inspected diff for a prose change. Compilation, a timestamp, or a worker's summary alone cannot prove a user-facing outcome.

- Check the thing the claim names: run the feature, read the stored value back, inspect the published artifact, or exercise the changed interface. A proxy is useful only for the narrower fact it actually proves.
- When a check fails, inspect the observation method as well as the system. Confirm the command, selector, version, environment, and input reached the intended artifact; distinguish a product failure from a stale or misdirected observation.
- Prefer a small deterministic check when it makes the important comparison reproducible. Keep its command, result, and artifact or head identity where the reviewer can inspect them. Retain the script when later verification or an audit needs it.

Investigate failures rather than hiding them, and state unavailable coverage precisely. Reuse valid evidence when its inputs are unchanged. Add or repeat checks only to resolve a material remaining risk or satisfy a required gate; deliver when the evidence is sufficient.
