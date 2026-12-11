---
name: deslop
description: Remove AI-generated code slop and clean up code style
---

# Remove AI code slop

Check the scoped diff against its actual base branch, including relevant uncommitted changes, and remove code slop introduced by this work. Preserve unrelated user edits.

## Focus Areas

- Extra comments that are unnecessary or inconsistent with local style
- Defensive checks or try/catch blocks that are abnormal for trusted code paths
- Casts to `any` used only to bypass type issues
- Deeply nested code that should be simplified with early returns
- Other patterns inconsistent with the file and surrounding codebase

## Guardrails

- Keep behavior unchanged unless the task also authorizes the bug fix. Inspect boundary conditions before deleting guards; a check that looks redundant may protect untrusted input.
- Prefer minimal, focused edits over broad rewrites.
- Keep the final summary concise (1-3 sentences).
