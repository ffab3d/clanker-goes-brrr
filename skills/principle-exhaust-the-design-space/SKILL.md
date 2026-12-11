---
name: principle-exhaust-the-design-space
description: "Apply to novel UI interactions or architectural decisions with no useful precedent, especially when experience depends on feel. Compare competing shapes or prototypes against the same task before committing."
---

# Exhaust the Design Space

When a consequential choice has no established answer, build contrasting candidates instead of polishing the first idea. Two or three deliberately different sketches or prototypes often expose the tradeoffs; several cosmetic versions of one idea do not.

- For an interaction, put candidates side by side and run the same user task through each. Compare discoverability, effort, feedback, recovery, keyboard access, and the feel of the core loop. A claim about feel needs an interaction to try.
- For architecture, sketch types, signatures, state ownership, and module boundaries. Walk the same caller and failure scenario through each candidate to expose coupling, awkward transitions, or duplicated responsibility.
- Choose the smallest prototype that can distinguish the options. Record the deciding observation and the tradeoff accepted, then carry that evidence into implementation. Preserve any requested prototype deliverable.

Use the existing design when it already settles the question. Stop when the comparison supports a choice; this technique does not require competing implementations for a familiar local change.
