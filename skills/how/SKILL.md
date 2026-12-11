---
name: how
description: "Explain how code works, including ownership, runtime flow, and module boundaries. Use for code walkthroughs, subsystem architecture, or deciding where a change belongs. Use why for motivation."
---

# How

Answer the user's question from the code. State a reasonable scope interpretation and explore; ask only when the ambiguity changes the answer materially.

Build an architectural account that an engineer unfamiliar with the area can use to work in it confidently. Start at the user's entry point, trace the relevant runtime flow, and identify the modules, state owners, boundaries, and data transformations that explain the behavior. For a placement question, connect the proposed change to the owning package and abstraction boundary. Match the depth to the reader; use [why](../why/SKILL.md) for historical motivation that source alone cannot establish.

For a broad subsystem, delegate a bounded read-only exploration if the current Codex session supports it. Give the worker the question, source paths, applicable instructions, and an explicit no-edits rule. Ask for the architecture, runtime path, important boundaries, and source evidence. Inherit the session model and use the actual tool schema.

For a small question or without delegation, explore directly. Do not turn delegation into a prerequisite for an explanation.

Read enough of the cited code to validate the account. Explain the mechanism in plain language, starting from the user's entry point, with links or file references for specific claims. Preserve uncertainty when the source does not establish a reason. Own the final explanation instead of forwarding an unchecked worker report.

**Reply:** the architectural explanation itself, with a representative flow or example, the important ownership and extension points, and source references. Preserve the user's requested format; do not turn an exploration into an implementation change.
