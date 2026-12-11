# Continue long work

Long work needs a checkable finish condition, a record of progress, and a way to recover when the session changes. The workflow continues authorized work while the runtime is active. It cannot promise execution after a process exits or a device disconnects.

## Give a complete handoff

```text
$poteto-mode migrate every caller to the new parser in a fresh worktree off main.
Done means zero old callers, all parser fixtures passing, and the old API deleted.
Keep a decision log and a checkpoint. Continue through implementation and verification.
Open a PR when ready. If a required capability blocks you, record exactly what remains.
```

This carries the goal, completion checks, work location, requested delivery, and blocked-state behavior. Existing authorization remains valid across the task. Saying that you are stepping away does not bypass sandbox rules, credential requirements, or an approval imposed by the runtime.

## Work in verifiable units

For each meaningful unit, make the smallest justified change, run the relevant check, and record the result. If several attempts fail for the same reason, test the premise before repeating the approach. Do not silently relax the finish condition to claim success.

Use the [Autonomous run playbook](../../skills/poteto-mode/playbooks/autonomous-run.md) for sustained execution and [`show-me-your-work`](../../skills/show-me-your-work/SKILL.md) for decisions worth auditing. A decision log records choices and evidence; it does not need to transcribe every tool call.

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
$poteto-mode pause safely and leave a checkpoint for the next session.
```

The [Pause safely playbook](../../skills/poteto-mode/playbooks/pause-safely.md) preserves the work and records the resume point. A later session uses [Session pickup](../../skills/poteto-mode/playbooks/session-pickup.md). A checkpoint records progress; it does not create an automatic future wake-up.

If the host offers scheduled or background execution and the user asks for it, configure the actual capability and verify that it was created. Otherwise report that the current task can resume from its checkpoint. Do not simulate persistent work with a promise.

## Handle a queue

[Autopilot-stack](../../skills/poteto-mode/playbooks/autopilot-stack.md) prepares and verifies a queue for review. [Autopilot-full](../../skills/poteto-mode/playbooks/autopilot-full.md) includes delivery when the user has authorized it. Give each work item one owner, prevent shared-file collisions, and verify the integrated result.

```text
$poteto-mode prepare these five independent changes as verified PRs. I will merge them.
```

Separate worktrees isolate files, but shared ports, build caches, credentials, and external services still need explicit ownership. Use independent workers only where the current environment can support them.

## Catch up afterward

[`ketchup`](../../skills/ketchup/SKILL.md) summarizes current-session progress. [`show-me-your-work`](../../skills/show-me-your-work/SKILL.md) audits a decision trail. A useful report leads with the outcome, then the evidence, remaining work, and any decision that really needs you.

Next: [Use the principles](08-principles.md).
