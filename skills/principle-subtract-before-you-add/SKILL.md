---
name: principle-subtract-before-you-add
description: "Apply when sequencing an addition, refactor, or rewrite. Remove dead code, redundant validators, and stub references first, then build on the simpler base."
---

# Subtract Before You Add

When evolving a system, remove complexity first, then build. Default to subtraction.

Make simplification a continual investment. Leave the design slightly simpler and more capable behind the same or smaller surface than you found it.

- Sequence removal before construction
- Cut before you polish (get to the minimum before investing in quality)
- Design for observed usage, not speculative edge cases
- No speculative validators, parsers, or guards beyond what the spec demands
- Simplify prompts by removing duplicated rules, obsolete harness assumptions, conflicting instructions, and templates that do not serve the task
- Judge a reference by the job it does for the skill: concrete techniques, examples, failure modes, and decision criteria are useful even when a model already knows the subject. Delete a reference that contributes none of these rather than leaving a stub; do not use familiarity with the topic as evidence that its guidance is redundant
