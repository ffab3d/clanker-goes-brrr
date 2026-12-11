---
name: arena
description: "Produce independent candidates for one task, compare them against a concrete rubric, and combine the strongest parts. Use for $arena, competing prototypes, or a consequential design with several plausible shapes."
---

# Arena

Use this when competing attempts can settle a real design uncertainty. Keep an existing plan brief; a small decision needs two candidates, not an open-ended tournament.

## Phase A: Frame

1. State the artifact and define 3–6 observable criteria before generating candidates. Candidates receive the task and constraints, without the coordinator's preferred answer.
2. Choose two or three different approaches or review perspectives. Use the session's Codex model and reasoning settings by default. Change them only for a user-requested comparison supported by the actual delegation tool.
3. Give each writer a disjoint output directory or an isolated worktree. A branch name alone does not isolate a working directory. Include the exact input revision and uncommitted changes when they are part of the task.
4. Check the available delegation tools and concurrency limit. If delegation is absent, produce candidates sequentially and label the comparison as a single-agent pass. Do not invent independent reviewers.

## Phase B: Fan out

Use the available Codex delegation API, following the [runtime contract](../../docs/codex-runtime.md). Each brief names the goal, source paths, approach, write scope, verification, and output path. Ask for the artifact, a short rationale, and the commands or evidence supporting it. Pass file pointers instead of large copied payloads.

Work on independent coordination or verification while candidates run. Inspect completed artifacts; a progress message is not completion. If a candidate fails, complete its scope or record the missing comparison.

## Phase C: Cross-judge

When the decision warrants independent review and a slot is available, start a fresh read-only reviewer. Give it candidate artifacts and the rubric without revealing which candidate the coordinator prefers. Use the session model unless the user requested another supported model. A different perspective is useful without a different vendor.

For a small decision, or without delegation, score the candidates yourself and state that no independent judge ran.

## Phase D: Pick

Read each candidate and score it against the same criteria. Investigate disagreements with the reviewer rather than voting by count. Prefer the smaller surface and clearer ownership when outcomes are otherwise equivalent.

## Phase E: Graft

Adopt the best coherent base and only the concrete improvements another candidate demonstrates. Reimplement a graft in the chosen design rather than pasting incompatible abstractions. If candidates converge, no graft is needed. If they expose a missing requirement, resolve that requirement with the smallest useful probe before another round.

## Phase F: Verify

Verify the combined artifact against the original goal. A candidate's test result does not verify the synthesized result. Once the relevant behavior and required repository gates pass, finish; do not start another contest without a concrete unresolved risk.

## Output

Deliver the artifact with the choice, useful grafts, rejected alternatives, independent review status, verification evidence, and any missing coverage.
