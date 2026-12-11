---
name: arena
description: "Produce independent candidates for one task, compare them against a concrete rubric, and combine the strongest parts. Use for $arena, competing prototypes, or a consequential design with several plausible shapes."
---

# Arena

Use competing attempts to settle a real design uncertainty. Keep a phase checklist for a substantial arena: Frame, Fan out, Cross-judge, Pick, Graft, Verify. The candidate task is the shared contract; the result is one coherent artifact rather than a collection of unrelated attempts.

## Phase A: Frame

1. State the artifact and the source inputs every candidate receives, including the exact revision and relevant uncommitted changes.
2. Define a concrete rubric before generation, usually a few gradeable criteria such as correctness, fit to the existing interface, reader load, and a task-specific performance or interaction property. Give candidates the real task requirements without the coordinator's preferred answer or hidden scoring notes.
3. Choose materially different approaches or review perspectives. Use enough candidates to expose the decision without starting an open-ended tournament; honor an explicit requested comparison. Inherit the session's Codex model/effort unless the user requested another choice supported by the actual tool. Repeated runs of one available model can still provide distinct attempts; do not claim cross-model coverage.
4. Give each writer a disjoint output directory or isolated worktree. Check actual delegation/concurrency capabilities. Without delegation, produce the alternatives sequentially and label the result as a single-agent comparison, not independent review.

## Phase B: Fan out

Use the available Codex delegation API under the [runtime contract](../../docs/codex-runtime.md). Each brief names the task, shared grounding paths, assigned approach, write scope, verification, and output location. Ask for the artifact and a short rationale explaining alternatives considered and rejected, plus commands/evidence supporting the result.

Run independent candidates concurrently within available slots while doing useful coordination or inspection. A progress message is not completion. If a candidate drops out, note the missing perspective, retry with a concrete cause when useful, or complete its scope before claiming the requested coverage.

## Phase C: Cross-judge

When the decision warrants independent review, give a fresh read-only reviewer the artifacts by neutral path labels and the rubric. Keep the coordinator's preferred winner out of the brief. Ask for criterion-by-criterion scores, evidence, and a recommended base. Use the inherited model unless an authorized supported comparison calls for another; vendor diversity is not a requirement.

For a small decision or unavailable delegation, score the candidates directly and state that no independent judge ran. Do not turn an explicit independent-review requirement into self-review without identifying the gap.

## Phase D: Pick the base

Read every completed candidate end to end. Score against the same criteria rather than holistic preference, and compare the reasons with the judge's verdict. Disagreement calls for examining the evidence or ambiguous criterion, not voting by count. Prefer a base a maintainer can extend without breaking invariants; when outcomes tie, clearer ownership and a smaller API are useful tie-breakers.

## Phase E: Graft

Review each losing candidate for a concrete improvement worth porting. Keep the chosen base's organizing model and reimplement the graft coherently instead of pasting incompatible abstractions. Record its source and why it improves the result.

Convergence is useful evidence and needs no forced graft. Wide divergence may expose an underspecified requirement; settle that specific uncertainty before another round rather than averaging incompatible designs. Keep exploration bounded by the decision and task budget.

## Phase F: Verify

Verify the synthesized artifact against the original goal; individual candidate results do not prove the integration. If verification finds a miss, distinguish a missing requirement/rubric from a missed candidate insight or a faulty graft, then fix that cause. Stop once relevant behavior and required gates pass unless a concrete risk remains.

## Output

Deliver the synthesized artifact with the base and rationale, rubric comparison, judge status, each useful graft and source, rejected alternatives, convergence/dropouts, and verification evidence. Keep raw worker logs in artifacts rather than pasting them into the synthesis.
