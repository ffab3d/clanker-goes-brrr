# Continue long work

Long work needs a checkable finish condition, a record of progress, and a way to recover when the session changes. The workflow continues authorized work while the runtime is active. It cannot promise execution after a process exits or a device disconnects.

## Give a complete handoff

```text
$brrr-mode migrate every caller to the new parser in a fresh worktree off main.
Done means zero old callers, all parser fixtures passing, and the old API deleted.
Keep a decision log and a checkpoint. Continue through implementation and verification.
Open a PR when ready. If a required capability blocks you, record exactly what remains.
```

This carries the goal, completion checks, work location, requested delivery, and blocked-state behavior. Existing authorization remains valid across the task. Saying that you are stepping away does not bypass sandbox rules, credential requirements, or an approval imposed by the runtime.

## Make the unattended run inspectable

Before relying on a new repeated workflow, observe a representative unit and confirm what counts as success. Give the worker access to the actual verification path, logs, or profiler needed for that judgment. Each stage should return evidence and be able to stop an invalid result from advancing: an unconfirmed report is not a reproduced bug, and an unverified patch is not a ready fix.

Use the [decision-trail skill](../../skills/show-me-your-work/SKILL.md) for consequential choices. Record the decision, reason, evidence pointer, and result, including discarded approaches. A duration is a resource bound; the finish condition still needs an observable result. A repeated failure or plateau calls for a different hypothesis, not a quieter acceptance bar.

## Work in verifiable units

For each meaningful unit, make the smallest justified change, run the relevant check, and record the result. If the chosen implementation creates an obstacle, change that approach within the task's scope. A real user constraint, policy boundary, or inaccessible dependency can block work; a replaceable implementation choice usually calls for another approach. Complete unaffected work and clarify before substituting a materially different outcome.

Luna's [work-unit adjustment](../../skills/brrr-mode/references/model-tuning.md) makes each unit's input, owned scope, output, and check explicit. Finishing one unit is progress toward the shared goal; continue through the remaining units. Astra and Terra retain the same whole-task completion requirement.

If attempts fail for the same reason, test the premise before repeating them. Use the [Autonomous run playbook](../../skills/brrr-mode/playbooks/autonomous-run.md) for sustained execution and [`show-me-your-work`](../../skills/show-me-your-work/SKILL.md) for consequential decisions. When the surface and output contract allow updates, report natural milestones roughly every minute during active work. Skip unchanged waiting updates. A decision log records choices and evidence; it does not need to transcribe every tool call.

## Keep a checkpoint

A checkpoint should let another Codex session continue without replaying the whole conversation:

- The original goal, acceptance checks, constraints, and authorized delivery.
- Repository, worktree, branch, and current commit; note uncommitted changes.
- Completed work and the evidence supporting it.
- Decisions, rejected approaches, and unresolved blockers.
- Active workers or processes, if any, with their ownership and outputs.
- The next concrete action and the remaining verification.

Update it at meaningful boundaries and before a planned handoff. On pickup, check the current files and branch against the note. Treat a stale test result or a worker that no longer exists as something to reconcile.

## Pause and resume

```text
$brrr-mode pause safely and leave a checkpoint for the next session.
```

The [Pause safely playbook](../../skills/brrr-mode/playbooks/pause-safely.md) preserves the work and records the resume point. A later session uses [Session pickup](../../skills/brrr-mode/playbooks/session-pickup.md). A checkpoint records progress; it does not create an automatic future wake-up.

If the host offers scheduled or background execution and the user asks for it, configure the actual capability and verify that it was created. Otherwise report that the current task can resume from its checkpoint. Do not simulate persistent work with a promise.

## Handle a queue

[Autopilot-stack](../../skills/brrr-mode/playbooks/autopilot-stack.md) prepares and verifies a queue for review. [Autopilot-full](../../skills/brrr-mode/playbooks/autopilot-full.md) includes delivery when the user has authorized it. Give each work item one owner, prevent shared-file collisions, and verify the integrated result.

```text
$brrr-mode prepare these five independent changes as verified PRs. I will merge them.
```

Separate worktrees isolate files, but shared ports, build caches, credentials, and external services still need explicit ownership. Use independent workers only where the current environment can support them.

## Catch up afterward

[`ketchup`](../../skills/ketchup/SKILL.md) summarizes current-session progress. [`show-me-your-work`](../../skills/show-me-your-work/SKILL.md) audits a decision trail. A useful report leads with the outcome, then the evidence, remaining work, and any decision that really needs you.

```text
$show-me-your-work audit the migration run. identify the decisions with weak evidence, reverted approaches, and anything that still needs my attention.
```

Read the flagged decisions and their evidence first. Check that the recorded successful revision is still the branch being delivered, and that failures were resolved rather than hidden by changing the measurement. The checkpoint tells the next session where to resume; the decision trail helps a reviewer assess how the run got there.

Next: [Use the principles](08-principles.md).
