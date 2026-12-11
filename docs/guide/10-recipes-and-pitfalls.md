# Recipes and pitfalls

Use real paths, symptoms, and completion checks. The task can be brief when the conversation already carries the context.

## Understand or review

```text
$poteto-mode investigate why the cache survives logout. don't edit code. separate observed behavior from hypotheses.
```

```text
$how explain cancellation in this subsystem, then use $why to check the recorded reason for the retry limit.
```

```text
$interrogate review the whole branch. keep findings that demonstrate a real bug or behavior regression.
```

## Build and verify

```text
$poteto-mode reproduce the duplicate write with the saved fixture, fix the cause, and rerun the same check.
```

```text
$poteto-mode add --json output. preserve the existing text output and verify both against the sample project.
```

```text
$poteto-mode move the parser into one module with no behavior change. compare the old and new results on the fixtures.
```

```text
$benchmark-checklist verify this reported 40% improvement before it goes in the PR.
```

## Compare or divide work

```text
$arena compare two cache key designs against the invalidation cases. recommend one from the observed results.
```

```text
$swarm check each package against its check script. use disjoint scopes and return one report with any gaps.
```

## Continue or hand off

```text
$poteto-mode continue from the checkpoint. preserve the original acceptance checks and verify the current branch before using old results.
```

```text
$poteto-mode migrate all callers, delete the old API, and verify the fixtures. keep a checkpoint and open a PR when ready.
```

```text
$poteto-mode prepare these changes as verified PRs. leave merging to me.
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

A hypothesis should be tested. A review comment should be judged on its evidence. A checkpoint should be reconciled with current state. None of these needs a large ceremony when the task is small.

Back to the [guide index](README.md).
