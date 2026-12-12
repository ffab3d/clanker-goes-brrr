---
name: deslop
description: "Review a scoped diff for unnecessary or inconsistent code and make focused cleanup changes. Use for $deslop or a requested code cleanup."
---

# Remove AI code slop

Check the scoped diff against its actual base branch, including relevant uncommitted changes, and remove code slop introduced by this work. Preserve unrelated user edits.

## Focus Areas

- Extra comments that are unnecessary or inconsistent with local style
- Defensive checks or try/catch blocks that are abnormal for trusted code paths
- Casts to `any` used only to bypass type issues
- Deeply nested control flow where a guard clause or early return would make the normal path clearer without changing behavior
- Structure that obscures the behavior compared with the surrounding code
- Other patterns inconsistent with the file and surrounding codebase

## Guardrails

- Keep behavior unchanged unless the task also authorizes the bug fix. Inspect boundary conditions before deleting guards; a check that looks redundant may protect untrusted input.
- Prefer minimal, focused edits over broad rewrites.
- Report meaningful changes and verification at the depth needed to review them.
