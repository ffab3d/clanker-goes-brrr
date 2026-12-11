---
name: principle-experience-first
description: "Use when evaluating a concrete product or UX tradeoff. Assess the intended user's workflow while preserving the requested outcome, accessibility, and existing contracts."
---

# Experience First

Evaluate the result from the perspective of whoever uses it: an end user, a library consumer, or a colleague maintaining the system. Start with the requested outcome and the constraints of that audience.

- Examine the parts of the workflow affected by the change, including understandable feedback, error recovery, accessibility, and compatibility where relevant.
- Simplify controls or prioritize features when the task allows those choices. Preserve explicit requirements; explain a material tradeoff when constraints prevent satisfying them together.
- Use a prototype when it can resolve a specific design uncertainty more cheaply than changing the working implementation. Choose the fidelity needed for that decision.
- Weigh implementation and maintenance costs alongside user benefit. A useful existing convention or API contract may matter more than local polish.

Explain significant choices in terms of their effect on the user's task.
