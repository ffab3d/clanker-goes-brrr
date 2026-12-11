---
name: swarm
description: "Split independent work into bounded Codex tasks, collect every result, and deliver one verified outcome. Use for $swarm, parallel coverage, exploration, or explicit races."
---

# Swarm

## Frame

1. State the done condition and inventory the required slices. For a race, declare first pass, rank all, or best-of before launching.
2. Delegate only work with a clear boundary and useful independent output. Keep the active dependency chain with the coordinator. Respect the session's concurrency limit and queue additional slices.
3. Inherit the current Codex model and effort. Only use different settings when the user requested them and the current tool supports them.
4. Assign disjoint files, output directories, or isolated worktrees. Never assume a subagent gets its own filesystem. Name input revisions, including relevant uncommitted changes; measurements also name the sample method and order.

## Fan out

Use the available Codex tools, as described in the [runtime contract](../../docs/codex-runtime.md). Each brief stands alone and gives the goal, scope, source paths, ownership, verification command or observable result, and return format. A read-only brief explicitly forbids edits. Review agents receive artifacts without the implementer's preferred verdict.

Require `PASS`, `ISSUES`, or `BLOCKED`, with changed paths, commands actually run, observed results, and remaining gaps. Workers report all proven defects in their slice. Reports stay concise; raw logs remain in files.

Continue useful independent work while workers run. Reuse an agent when its retained context matters; use a fresh one for an independent review. Without delegation, run the slices sequentially and say so.

## Aggregate

Inspect terminal results and the resulting diff. Verify evidence and integrate accepted changes. A worker's claim of success does not prove that integration works. Re-run checks invalidated by integration, not every check already justified by unchanged code.

Resolve missing slices before declaring coverage complete. Retry a failed slice once with the concrete failure, complete it yourself, or mark the coverage gap. `BLOCKED`, missing evidence, and an unavailable check never count as a pass. Drain or stop outstanding workers before returning the final result.

## Report

Return one result with completed slices, the meaningful verification, proven issues, and gaps. Mention the race rule when relevant. Continue through authorized implementation and verification; the fan-out report is not a substitute for the requested finished work.
