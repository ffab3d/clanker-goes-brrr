---
name: correct
description: "Find recurring repository mistakes and prevent them through architecture, types, actionable lint or CI checks, behavior tests, and focused guidance. Prove prevention against a real violation, assess feedback on evidence, and stay in scope. Use for $correct or a recurring-error audit."
---

# Correct

Use the correction or repository scope the user supplied. Separate a requested preference or changed requirement from a claim about how the system works. Honor the requested outcome, and assess technical claims against the code, requirements, and observed behavior before adopting them.

## Establish the problem

Read relevant supplied feedback, recent commits, reverts, review comments, tests, operational instructions, and comments explaining workarounds. Identify the actual failure and its cause. Group mistakes into classes: two supported occurrences establish recurrence, while a severe single failure can still justify prevention. Record the examples and prioritize by consequence and recurrence.

If feedback is mistaken or evidence is incomplete, explain the specific disagreement or uncertainty. Do not change a correct implementation or encode a false rule merely to agree. A valid one-off correction can warrant a local fix without a new repository policy.

Design for a contributor who opens only the relevant files and copies the nearest example. A change that looks valid from that local view should be valid for the repository. Look for misleading examples, parallel sources of truth, and obsolete paths that make the mistake easy to repeat.

## Fix each class at the highest useful level

Use this prevention ladder within the authorized scope. Prefer a structural fix when it removes the error class at a justified cost; a small one-off correction does not require redesigning the repository.

1. **Architecture:** give each state one owner and each task one supported route. Hide internals so an invalid import fails. Replace hand-synchronized lists with one source of truth. Remove obsolete examples or dead paths that contributors would copy.
2. **Types and interfaces:** make the invalid state or call unrepresentable when practical. Prefer a clear boundary or typed API to repeated defensive checks at every caller.
3. **Lint or CI:** if bad code still compiles, use a check with an actionable diagnostic naming the file, type, or function to use instead. Reuse existing enforcement. When legacy violations are widespread, consider blocking new violations without requiring an unrelated wholesale migration.
4. **Behavior tests:** verify the actual failure and its intended outcome. A test that still passes when the behavior breaks needs repair; a test that fails only because internals changed may be testing the wrong contract.
5. **Guidance:** retain judgment, ownership, requirements, and rationale that enforcement cannot convey. A prose rule alone cannot prevent a contributor from skipping it; do not use another paragraph as a substitute for an available, justified check.

Complete the authorized correction and affected verification. Explain why a higher level was unsuitable when a lower one is chosen. Keep unrelated prevention work as an explicit follow-up, and group fixes by error class so the resulting change remains reviewable.

## Verify and record

Check the corrected behavior with the relevant existing verification. Prove a new enforcement check fails on a real past mistake or a faithful minimal reproduction and passes a legitimate case. Use the same command locally and in CI when CI enforcement is part of the task. Do not add tests solely to mirror a reversible wording or style change.

For a recurring-error audit, maintain the repository's rule-to-enforcement record when one exists, or add a concise mapping where future contributors need it. Record the rule, the enforcing location or command, and any remaining judgment. Remove obsolete instructions once the invalid state is genuinely impossible; keep a discovery pointer or rationale when still useful. Do not treat a new user correction as permission to install unrelated global policy.

An exception should name its scope and reason and follow the project's owner, approval, and expiry requirements. Do not invent a mandatory approval step that the repository does not require. Stop additional checks once the meaningful recurrence risk is covered.

**Reply:** each supported class and its evidence, the correction and prevention level, why a higher level was unsuitable, the failing/passing verification, and any unresolved or unadopted feedback. Follow the user's output contract when it specifies another form.
