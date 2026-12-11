# Route work through poteto-mode

`poteto-mode` reads the goal, selects a playbook, and carries out its useful steps. The parent keeps ownership of the task through implementation, verification, and the delivery you requested.

## What goes in a prompt

A useful prompt carries the goal, a check for completion, relevant evidence, and real constraints. Include whichever are already known; Codex should investigate facts it can obtain itself.

```text
$poteto-mode the csv export drops its last row. failing job id is 4812. reproduce it, fix the cause, and verify the 60k-row fixture exports every row. show the row counts before and after.
```

The common routes are:

| Request | Route |
|---|---|
| Explain or investigate without editing | Investigation |
| Repair a defect | Bug fix |
| Add or change behavior | Feature |
| Preserve behavior while changing structure | Refactoring |
| Diagnose measured slowness | Perf issue |
| Resolve an empirical design choice | Prototype |
| No existing playbook fits | figure-it-out |

The [playbooks](../../skills/poteto-mode/playbooks/) hold the details. A small change does not need every supporting skill or a large plan.

## Separate the symptom from your hypothesis

Give the observation first. Add a suspected cause as a hypothesis to test, not as a conclusion the agent must defend. For a noisy report, ask for a brief restatement before action:

```text
$poteto-mode read this thread, state the underlying issue in plain words, then investigate. don't change code yet.
```

[`in-your-own-words`](../../skills/in-your-own-words/SKILL.md) gives the restatement alone. [`sharpen`](../../skills/sharpen/SKILL.md) and [`reframe`](../../skills/reframe/SKILL.md) help when the prompt itself is the requested deliverable.

## Follow up without restarting

Once the task is established, `continue` or `do it` is enough. A clarification updates the current objective; it does not erase the earlier constraints or completed work. Say `new task` when changing the objective.

For long tasks, record the goal, decisions, verification, and next step in a checkpoint. After compaction or handoff, the agent should read it and reconcile it with the current branch and files. A durable note helps recovery; it does not replace checking live state.

## Partition parallel work

For independent edits, give each worker a disjoint file scope or its own worktree. Also separate ports, databases, generated files, and build outputs when they could collide. Use the actual delegation tool exposed by the session and respect its concurrency limit.

```text
$poteto-mode migrate the parser callers. split independent packages between workers, with one owner per file, and verify the integrated result.
```

If delegation is unavailable, the parent can run the slices sequentially and report that fact. It must not describe a second self-review as an independent review.

Next: [Understand the code](03-understand.md).
