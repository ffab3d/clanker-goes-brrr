# clanker-goes-brrr

A Codex-first adaptation of pstack and `poteto-mode`. The goal is to carry engineering work through implementation and verification, with small diffs and evidence that the requested behavior works.

This repository is the source bundle. Keep its `skills/`, `agents/`, and supporting files together. See [setup](docs/guide/01-setup.md) for skill discovery and [upstream sources](UPSTREAMS.md) for attribution and licenses.

## Start a task

When the skills are available to Codex, invoke the entry point explicitly:

```text
$poteto-mode the export drops its last row after a retry. reproduce it, fix the cause, and verify the saved fixture exports every row.
```

You can also give Codex the absolute path to this checkout's `skills/poteto-mode/SKILL.md` and ask it to read and use that file. Loading one file without the rest of the bundle loses its playbooks and sibling skills.

Use [`setup-pstack`](skills/setup-pstack/SKILL.md) to check the project's instructions, available tools, and verification path. It uses the active Codex model and capabilities. The [guide](docs/guide/README.md) walks through a complete task; [`poteto-help`](skills/poteto-help/SKILL.md) answers questions about which workflow fits.

## What the Codex port optimizes

| Workflow risk | Response built into the workflow |
|---|---|
| Stopping after a plan or asking whether to continue | Execute authorized work until the finish condition is met or a concrete blocker remains. |
| Re-asking for decisions already made | Carry the user's scope, preferences, and authorization through the task. |
| Losing the task during compaction or handoff | Keep a concise checkpoint with the goal, current branch and commit, decisions, evidence, and next action. Reconcile it with live state when resuming. |
| Loading too much context | Read the matching playbook and relevant skills on demand. Delegate bounded searches when useful and keep evidence summaries in the main thread. |
| Spending more time on ceremony than the change | Scale planning, delegation, and testing to the actual risk. Stop expanding verification once the acceptance checks and required gates resolve it. |
| Confusing a plausible report with proof | Record what actually ran, its result, and the artifact or revision it checked. Report unavailable checks as gaps. |
| Overlapping workers or fictional tool capabilities | Give workers explicit scopes and use the tools the current session exposes. Inherit the active model unless the user chooses supported alternatives. |

These are workflow risks the port is designed to reduce. They are not claims that every Codex version has the same limitations. [Codex runtime guidance](docs/codex-runtime.md) separates documented behavior from the precautions used here.

## The work loop

1. Read the applicable repository instructions and establish the requested outcome.
2. Choose the smallest useful plan and a check for completion.
3. Implement a verifiable unit, using independent workers when they save time or improve scrutiny.
4. Check the real result and fix what the evidence disproves.
5. Report what changed, what passed, and any remaining gap. Carry out requested delivery within the authorization already given.

[`poteto-mode`](skills/poteto-mode/SKILL.md) owns this loop. It loads a playbook for the task and uses supporting skills when they earn their cost.

## Useful entry points

| Need | Skill |
|---|---|
| Complete engineering work | [`poteto-mode`](skills/poteto-mode/SKILL.md) |
| Check the environment and verification path | [`setup-pstack`](skills/setup-pstack/SKILL.md) |
| Understand behavior, history, or a design | [`how`](skills/how/SKILL.md), [`why`](skills/why/SKILL.md), [`teach`](skills/teach/SKILL.md) |
| Recover supplied context | [`recall`](skills/recall/SKILL.md) |
| Settle ownership and interfaces | [`architect`](skills/architect/SKILL.md) |
| Compare independent attempts | [`arena`](skills/arena/SKILL.md) |
| Split independent scopes | [`swarm`](skills/swarm/SKILL.md) |
| Challenge a diff with evidence | [`interrogate`](skills/interrogate/SKILL.md), [`blast-radius`](skills/blast-radius/SKILL.md) |
| Reproduce a bug through a cheap test | [`tdd`](skills/tdd/SKILL.md) |
| Drive the real CLI or UI | [`control-cli`](skills/control-cli/SKILL.md), [`control-ui`](skills/control-ui/SKILL.md) |
| Build a reusable app check | [`create-verification-skill`](skills/create-verification-skill/SKILL.md) |
| Check a property beyond example tests | [`create-formal-verification-skill`](skills/create-formal-verification-skill/SKILL.md), [`statechart`](skills/statechart/SKILL.md) |
| Validate a measured number | [`benchmark-checklist`](skills/benchmark-checklist/SKILL.md) |
| Clean code and prose | [`deslop`](skills/deslop/SKILL.md), [`no-comments`](skills/no-comments/SKILL.md), [`unslop`](skills/unslop/SKILL.md) |
| Keep a reviewable decision trail | [`show-me-your-work`](skills/show-me-your-work/SKILL.md) |
| Improve recurring workflows | [`correct`](skills/correct/SKILL.md), [`reflect`](skills/reflect/SKILL.md), [`no-prose`](skills/no-prose/SKILL.md) |

The full [skill directory](skills/) also contains focused writing, explanation, verification maintenance, and principle skills. [`poteto-help`](skills/poteto-help/SKILL.md) routes by the actual question.

## Playbooks

| Task | Playbook |
|---|---|
| Find facts or explain a cause | [Investigation](skills/poteto-mode/playbooks/investigation.md) |
| Repair broken behavior | [Bug fix](skills/poteto-mode/playbooks/bug-fix.md) |
| Add behavior or change structure | [Feature](skills/poteto-mode/playbooks/feature.md), [Refactoring](skills/poteto-mode/playbooks/refactoring.md) |
| Improve a measurement | [Perf issue](skills/poteto-mode/playbooks/perf-issue.md), [Hillclimb](skills/poteto-mode/playbooks/hillclimb.md) |
| Diagnose a process or profile | [Runtime forensics](skills/poteto-mode/playbooks/runtime-forensics.md), [Trace forensics](skills/poteto-mode/playbooks/trace-forensics.md) |
| Resolve an empirical design question | [Prototype](skills/poteto-mode/playbooks/prototype.md), [Visual parity](skills/poteto-mode/playbooks/visual-parity.md) |
| Author or evaluate a skill | [Authoring a skill](skills/poteto-mode/playbooks/authoring-a-skill.md), [Eval](skills/poteto-mode/playbooks/eval.md) |
| Prepare or track a PR | [Opening a PR](skills/poteto-mode/playbooks/opening-a-pr.md), [Babysit](skills/poteto-mode/playbooks/babysit.md) |
| Carry out authorized delivery | [Shipping](skills/poteto-mode/playbooks/shipping.md), [Autopilot-full](skills/poteto-mode/playbooks/autopilot-full.md) |
| Prepare a queue for later review | [Autopilot-stack](skills/poteto-mode/playbooks/autopilot-stack.md) |
| Sustain or hand off work | [Autonomous run](skills/poteto-mode/playbooks/autonomous-run.md), [Session pickup](skills/poteto-mode/playbooks/session-pickup.md), [Pause safely](skills/poteto-mode/playbooks/pause-safely.md) |
| Plan phased work or reclaim worktrees | [Multi-phase plan](skills/poteto-mode/playbooks/multi-phase-plan.md), [Worktree cleanup](skills/poteto-mode/playbooks/worktree-cleanup.md) |

## Delegation

The parent owns the result. It gives each worker the goal, exact scope, relevant skill paths, constraints, and expected evidence, then reviews the returned work. Separate files or worktrees prevent conflicting edits. Fresh review helps challenge an implementation, even when the workers use the same model.

The files in [`agents/`](agents/) are role briefs to read or pass to a worker. Their filenames do not register custom agent types. When the current Codex surface has no delegation tool, execute the work sequentially and describe the review honestly.

## License

MIT. The original notices are preserved in [LICENSE](LICENSE) and [LICENSE.cursor-team-kit](LICENSE.cursor-team-kit). [UPSTREAMS.md](UPSTREAMS.md) records the source revision and the scope of this adaptation.
