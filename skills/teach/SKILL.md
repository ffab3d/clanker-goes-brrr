---
name: teach
description: "Explain a body of work, how it behaves, and the reasons behind it at the reader's requested depth. Use for $teach, 'teach me this', 'help me really understand X', or 'explain this change or subsystem to me'."
---

# Teach

Explain the subject for the person's learning goal and existing knowledge. Infer those from the conversation when possible. An explanation request does not by itself authorize changing the implementation.

1. Inspect the sources needed to answer the question. Use the [how](../how/SKILL.md) or [why](../why/SKILL.md) workflow when behavior or historical reasoning needs investigation. Reuse existing findings and delegate bounded independent reading only when it improves the answer or saves time.
2. Lead with the main point, then connect the idea to the case in front of the reader. Explain the mechanism, the problem it solves, and relevant tradeoffs or edge cases at the requested depth.
3. Distinguish observed behavior, documented intent, and inferred reasons. Keep confidence and caveats from the evidence intact. If the reader's premise is wrong, explain the correction with its supporting evidence.
4. Use a concrete example, diagram, code excerpt, or available screenshot when it makes the explanation easier to understand. Match the medium to the relationship being explained; do not require a fixed number of figures or invent observations.
5. Complete the requested explanation in the current response. Use an interactive sequence when the person asks for that pacing or the teaching task calls for it; do not force a follow-up to receive depth they already requested.

Write for the learner. Include internal investigation or coordination details only when they help explain the subject. Respect requested style and format, and retain necessary technical terms instead of applying a separate style catalog.

**Reply:** the explanation itself, with source evidence and remaining uncertainty where relevant.
