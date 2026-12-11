---
name: interrogate
description: "Find concrete failures in a change or design using independent adversarial perspectives and reproducible evidence. Use for $interrogate, adversarial review, stress testing, or finding blind spots."
---

# Interrogate

Review the requested change. Report findings; apply fixes only when the user also asked for fixes.

## Frame

Use the named scope, otherwise the branch diff from its merge base through the working tree. Read the goal, changed code, and applicable repository instructions. State any consequential interpretation and investigate before asking for information the repository can answer.

## Review

Select complementary perspectives relevant to the risk, such as caller behavior, state/concurrency, and verification gaps. Follow **arena**'s isolation and capability checks. Inherit the session's Codex model. A model comparison requires the user's request and supported settings.

Give fresh reviewers the scope, intent, input revision, and this brief, without the implementer's proposed verdict:

> Find changes that break the intended behavior. Give each finding a source location, triggering conditions, expected behavior, observed behavior, and the smallest repro command when it can run. Keep probes in your assigned scratch directory or worktree. Do not edit the implementation. Separate reproduced failures from source-proven defects and unresolved hypotheses. No findings is a valid result.

Without delegation, perform these passes sequentially and disclose that no independent review ran. Do not require runtime execution for a defect conclusively established by source, such as a removed required argument; explain the evidence and its limits.

## Verify

Inspect each finding against the real code. Re-run an inexpensive repro when it materially confirms the claim. Drop findings that contradict the goal, depend on speculative future work, or lack support. Merge duplicate root causes. Do not turn unavailable tests into clean review results or invent output.

## Output

Lead with actionable findings, ordered by impact, each with a location and evidence. Say `no verified findings` when none survive, then name material coverage gaps and whether independent review ran. Keep unresolved hypotheses separate from confirmed defects.
