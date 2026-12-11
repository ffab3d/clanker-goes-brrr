# Recipes and pitfalls

Use real paths, symptoms, and completion checks. The task can be brief when the conversation already carries the context.

## Understand or review

```text
$brrr-mode investigate why the cache survives logout. don't edit code. separate observed behavior from hypotheses.
```

```text
$how explain cancellation in this subsystem, then use $why to check the recorded reason for the retry limit.
```

```text
$interrogate review the whole branch. keep findings that demonstrate a real bug or behavior regression.
```

```text
$sharpen write the onboarding guide for the billing service.
```

`sharpen` improves the request by naming the raw material, methods, and checks an expert would use. It returns a prompt; it does not start the underlying task. Use `$teach` when you need the mechanism and tradeoff explained, and `$bro` when the previous explanation needs plain language.

## Build and verify

```text
$brrr-mode reproduce the duplicate write with the saved fixture, fix the cause, and rerun the same check.
```

```text
$brrr-mode add --json output. preserve the existing text output and verify both against the sample project.
```

```text
$brrr-mode move the parser into one module with no behavior change. compare the old and new results on the fixtures.
```

```text
$benchmark-checklist verify this reported 40% improvement before it goes in the PR.
```

```text
$create-formal-verification-skill check the retry queue. state the delivery guarantee, model the relevant interleavings, and show whether a message can be processed twice.
```

State the property precisely: transport delivery, processing, and a committed side effect can have different guarantees. Inspect the check's assumptions, bounds, and connection to the real code before treating a pass as evidence.

## Compare or divide work

```text
$arena compare two cache key designs against the invalidation cases. recommend one from the observed results.
```

```text
$swarm check each package against its check script. use disjoint scopes and return one report with any gaps.
```

```text
$brrr-mode prototype settings layouts behind a switcher. compare the same content and viewport, and capture the relevant interaction states.
```

Use the observed differences to settle the design, then plan the implementation as verifiable units. A useful prototype answers an uncertainty; it is not automatically production code.

## Write to a clear standard

```text
$technical-writing review the setup guide. check its prerequisites, action order, expected results, and ambiguous references.
```

```text
$unslop the PR description. preserve the evidence and caveats, but replace inflated wording and cut the repeated summary.
```

The named skill gives access to its full specialist checks. Keep the requested output format and project style while applying them.

## Continue or hand off

```text
$brrr-mode continue from the checkpoint. preserve the original acceptance checks and verify the current branch before using old results.
```

```text
$brrr-mode migrate all callers, delete the old API, and verify the fixtures. keep a checkpoint and open a PR when ready.
```

```text
$brrr-mode prepare these changes as verified PRs. leave merging to me.
```

## Correct drift

| Symptom | Useful correction |
|---|---|
| The agent stops after a plan | “Implement and verify the requested change; the plan is an intermediate step.” |
| It asks a question already answered | “Keep the scope and authorization established earlier.” |
| Context was lost | “Read the checkpoint, inspect the branch, and resume at the next incomplete step.” |
| It claims success from compilation alone | “Run the acceptance check and show the actual result.” |
| Testing expands without a new risk | “Complete the required gates, then deliver; identify the risk before adding another check.” |
| Workers overlap | “Assign one owner per file or a separate worktree per attempt.” |
| A tool or reviewer is unavailable | “Use the supported path and report the limitation accurately.” |
| An empirical choice becomes a long debate | “Run the smallest experiment that distinguishes the options.” |
| A skill lost its useful methods during simplification | “Restore the concrete rules and examples in that skill; keep them available on demand.” |
| A review accepts every objection | “Reproduce or disprove each finding, and explain consequential rejected findings.” |
| A performance claim lacks a causal explanation | “Identify the limiter and confirm equivalent work happened inside the timed interval.” |
| Repeated mistakes survive written reminders | “Use the recorded cases to find a structural fix or a check that catches the failure.” |

A hypothesis should be tested. A review comment should be judged on its evidence. A checkpoint should be reconciled with current state. None of these needs a large ceremony when the task is small.

Back to the [guide index](README.md).
