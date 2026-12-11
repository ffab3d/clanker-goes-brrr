---
name: correct
description: "Investigate recurring repository mistakes and apply a justified correction or prevention measure. Evaluate feedback against evidence and keep changes within scope. Use for $correct or a requested recurring-error audit."
---

# Correct

Use the correction or repository scope the user supplied. Separate a requested preference or changed requirement from a claim about how the system works. Honor the requested outcome, and assess technical claims against the code, requirements, and observed behavior before adopting them.

## Establish the problem

Read relevant supplied feedback, commits, reverts, tests, and operational instructions. Identify the actual failure and its cause. For a recurring-error audit, group supported examples and prioritize by consequence and recurrence.

If feedback is mistaken or evidence is incomplete, explain the specific disagreement or uncertainty. Do not change a correct implementation or encode a false rule merely to agree. A valid one-off correction can warrant a local fix without a new repository policy.

## Correct within scope

Choose the smallest maintainable change that addresses the supported cause. Depending on the problem, that may be a direct fix, a clearer interface, a type constraint, an existing check, a targeted behavior test, or a useful explanation. Consider a larger structural change only when its benefit and the authorized scope justify it.

Reuse enforcement that already exists. Add a check when it protects against a meaningful recurrence and its maintenance cost is justified. Retain documentation needed to explain requirements, ownership, or rationale even when code enforces part of the rule.

Complete the authorized correction and affected verification. Do not automatically widen it into a refactor, CI change, or rule table. Report useful prevention work outside the task's scope separately.

## Verify and record

Check the corrected behavior with the relevant existing verification. A new enforcement check should catch the supported violation and allow a legitimate case. Do not add tests solely to mirror a reversible wording or style change.

Record a lasting rule or exception where the repository expects it only when future work needs that information. Preserve real project approval requirements and stop additional checks once the remaining risk is covered.

**Reply:** the evidence, correction, prevention measure if justified, verification performed, and any unresolved or unadopted feedback.
