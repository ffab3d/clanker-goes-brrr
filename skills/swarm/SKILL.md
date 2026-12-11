---
name: swarm
description: "Split independent work into bounded Codex tasks, collect every result, and deliver one verified outcome. Use for $swarm, parallel coverage, exploration, or explicit races."
---

# Swarm

## Frame

1. State the done predicate and the artifact or report required. Choose the shape: partitioned coverage, a race on identical briefs, or a mix of independent slices and competing attempts.
2. For a race, declare the selection rule before launch. **First pass** selects the first result that actually satisfies the predicate; **rank all** waits for every required candidate and compares them; **best-of** selects or combines the strongest demonstrated parts and verifies the result. Winning one race does not discharge separate coverage slices.
3. Delegate work with clear ownership and useful independent output. Keep the active dependency chain with the coordinator. Respect the session's concurrency limit and queue additional slices.
4. Inherit the current Codex model and effort. For an explicitly requested model race, name each supported arm up front and record what actually ran. Do not substitute an unavailable model and report its result under the requested name.
5. Assign disjoint files, output directories, or isolated worktrees. Never assume a subagent has its own filesystem. Name exact input revisions and relevant uncommitted changes. A measurement brief also defines sample count, what one sample is, workload, and run order.

## Fan out

Use the available Codex tools described in the [runtime contract](../../docs/codex-runtime.md). Every brief stands alone: goal, source paths, exact slice/race arm, ownership, constraints, verification command or observable result, and return format. A read-only brief explicitly forbids edits. Reviewers receive artifacts without the implementer's preferred verdict.

Require **PASS**, **ISSUES**, or **BLOCKED**, with input revision/method when specified, changed paths, commands actually run, observed results, evidence locations, and remaining gaps. A worker reports every defect it can prove in its slice, rather than stopping at the first one. Keep reports concise and raw logs in files.

Continue independent work while workers run. Reuse an agent when retained context matters; use a fresh one for independent review. Without delegation, run slices sequentially and label the lack of independent coverage honestly.

## Aggregate

Inspect terminal results and actual artifacts. A measurement missing its required revision or method is not comparable; a success claim without the named evidence is not a pass. Retry the specific failed/missing slice with the concrete issue, complete it yourself, or record the coverage gap. Do not silently drop it from the denominator.

For coverage, account for every required slice. For a race, apply the rule declared up front and verify the winning artifact. Inspect integration and rerun checks invalidated by it, rather than every check already justified by unchanged code. Drain or stop outstanding workers safely before the final handoff, especially writers that could still change the result.

## Report

Return one consolidated result. A table of slice/owner or arm, verdict, evidence, and gap makes coverage easy to audit; follow it with proven issue summaries and the selection rule when relevant. Continue through authorized implementation and verification: a fan-out report does not replace requested finished work.
