---
name: interrogate
description: "Find concrete failures in a change or design using independent adversarial perspectives and reproducible evidence. Use for $interrogate, adversarial review, stress testing, or finding blind spots."
---

# Interrogate

Review the requested change. Report findings; apply fixes only when the user also asked for fixes.

## Frame

Use the named scope, otherwise the branch diff from its merge base through the working tree. Read the goal, changed code, and applicable repository instructions. State any consequential interpretation and investigate before asking for information the repository can answer.

Restate the intent in plain language from the user's request, commits, and PR description; use [in-your-own-words](../in-your-own-words/SKILL.md) when that framing needs care. Include relevant uncommitted changes in the reviewers' inputs. A review of an earlier committed tree does not cover the current working tree.

## Review

Select complementary perspectives relevant to the risk, such as caller behavior, state/concurrency, and verification gaps. Follow **arena**'s isolation and capability checks. Inherit the session's Codex model. A model comparison requires the user's request and supported settings.

Give fresh reviewers the scope, intent, input revision, and this brief, without the implementer's proposed verdict:

> Find changes that break the intended behavior. Give each finding a source location, triggering conditions, expected behavior, observed behavior, and the smallest repro command when it can run. Keep probes in your assigned scratch directory or worktree. Do not edit the implementation. Separate reproduced failures from source-proven defects and unresolved hypotheses. No findings is a valid result.

For a design or plan, use a small prototype or a probe of the current code when it can test the disputed premise. A reproduced finding includes the exact command, the output or artifact actually observed, and the result the intent requires. Do not present an unexecuted proposed repro as a run. Style, naming, and structural preferences are not defects unless they break a stated requirement or supported behavior.

Without delegation, perform these passes sequentially and disclose that no independent review ran. Do not require runtime execution for a defect conclusively established by source, such as a removed required argument; explain the evidence and its limits.

## Verify

Inspect each finding against the real code. Re-run an inexpensive repro when it materially confirms the claim. Drop findings that contradict the goal, depend on speculative future work, or lack support. Merge duplicate root causes. Do not turn unavailable tests into clean review results or invent output.

Keep the union of verified findings across reviewers. This is not a contest that selects one reviewer's list or discards a minority finding. Record why a candidate was dropped and retain any coverage limitation separately; lack of execution may limit a hypothesis without refuting it.

## Output

Lead with actionable findings, ordered by impact. For each, give the location, trigger, expected and actual behavior, the repro command and observed result when run, or the conclusive source evidence when not. Name which review perspective found it when useful. State the intent briefly enough to assess whether the finding breaks it.

Say `no verified findings` when none survive. Summarize dropped findings and their reasons by reviewer or perspective, then name material coverage gaps and whether independent review ran. Keep unresolved hypotheses separate from confirmed defects. Follow the user's output contract and do not apply fixes unless already authorized.
