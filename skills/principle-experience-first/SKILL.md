---
name: principle-experience-first
description: "Apply to product, UX, and feature-scope tradeoffs. Design around the user's core workflow, resolve interaction uncertainty with prototypes, and attend to the details that make the experience work."
---

# Experience First

Make the intended user's experience the target. An implementation shortcut that makes their task harder is a cost to account for, even when it makes the code easier to ship.

- **Tighten the core loop.** Identify the action the user repeats and the result they need. Each control, feature, or option should help that workflow or stay out of its way. Look for unnecessary decisions, hidden state, and repeated effort.
- **Polish the complete path.** Attend to alignment, spacing, transitions, response timing, feedback, empty and loading states, error recovery, and accessibility where the change touches them. A polished happy path alone does not make the feature usable.
- **Prototype uncertain interactions.** When the choice depends on feel, a small interactive or throwaway HTML prototype can reveal more than a prose argument. Use it to answer the specific question before an expensive implementation commitment.
- **Prioritize quality within the actual scope.** When feature selection is open, a smaller coherent experience can be better than many rough controls. Preserve every explicit requirement; do not silently drop requested functionality to achieve polish. Explain material tradeoffs when constraints cannot all be met.

The user may be an end user, a library consumer, or the colleague maintaining the code. Weigh their workflow, compatibility, and maintenance costs together, and explain significant choices from their perspective. Foundations determine the sequence of work; the experience determines what that work should achieve.
