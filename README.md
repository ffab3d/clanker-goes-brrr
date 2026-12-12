# clanker-goes-brrr

Codex-first engineering workflows, powered by `brrr-mode` and adapted from pstack. The goal is to carry engineering work through implementation and verification, with small diffs and evidence that the requested behavior works.

This repository is the source bundle. Keep its `skills/`, `agents/`, and supporting files together. See [setup](docs/guide/01-setup.md) for skill discovery and [upstream sources](UPSTREAMS.md) for attribution and licenses.

## Three-model focus

The intended Codex models are **GPT-6.3 Astra, GPT-6 Luna, and GPT-6.1 Terra**. The workflow adapts its guidance to the model already selected:

| Model | Emphasis |
|---|---|
| GPT-6.3 Astra | Explicit goals, real constraints, and acceptance evidence; flexible implementation methods and little extra scaffolding. |
| GPT-6 Luna | Concrete inputs, scope, output, and checks for each unit; complete the whole goal and check the final reply's format separately from saved files. |
| GPT-6.1 Terra | Current visual state and reference evidence for UI work; audience, purpose, source facts, and required form for writing. |

All three share the same completion, authorization, and verification contract. These are engineering choices for this model mix; [model tuning](skills/brrr-mode/references/model-tuning.md) records their sources and comparison cases. The bundle preserves the configured model and reasoning settings.

The [prompt validation record](docs/prompt-validation.md) documents a small exercise on all three targets, including the initial Luna format failure, the targeted correction, and the limits of the successful rerun.

## Start a task

When the skills are available to Codex, invoke the entry point explicitly:

```text
$brrr-mode the export drops its last row after a retry. reproduce it, fix the cause, and verify the saved fixture exports every row.
```

You can also give Codex the absolute path to this checkout's `skills/brrr-mode/SKILL.md` and ask it to read and use that file. Loading one file without the rest of the bundle loses its playbooks and sibling skills.

Use [`setup-pstack`](skills/setup-pstack/SKILL.md) to check the project's instructions, available tools, and verification path. It uses the active Codex model and capabilities. The [guide](docs/guide/README.md) walks through a complete task; [`brrr-help`](skills/brrr-help/SKILL.md) answers questions about which workflow fits.

## When a successful fix still leaves work

[**brrr-discover**](skills/brrr-discover/SKILL.md) follows the next real use before an interface or data model settles. For example, a clerk might copy every result to a script. Check what the script accepts. An existing export may be enough, or two callers might benefit from a shared operation. Try both with a duplicate display name and a denied record.

Full brrr-mode keeps its explicit entry point. It consults the companion for open choices and recurring work. The companion can also be selected independently by task description where available. On a narrow repair, finish the fix. Offer a single checked improvement only when the evidence and handoff warrant it.

- [Set up the companion or a project cue](docs/guide/01-setup.md#use-discovery-on-ordinary-requests)
- [Browse examples by the work left over](skills/brrr-discover/SKILL.md#choose-by-observed-friction)
- [Measure how often the owner has to supply the idea](docs/discovery-field-check.md)

The examples are self-contained experiments, each with a reason to choose differently. The workflow itself needs no Python. To try the examples or test the optional counter from the bundle root, use Python 3.10+.

```sh
python3 -B -m doctest -v skills/brrr-discover/references/reach.md
python3 -B -m unittest discover -s skills/brrr-discover/scripts -v
```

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

Use these controls for observed workflow gaps. Start with the existing prompt and model defaults, remove redundant broad instructions one at a time, and retain the conventions, design requirements, and output formats the application relies on. Compare changes on representative tasks at production reasoning settings. [Codex runtime guidance](docs/codex-runtime.md) records the GPT-6.3 and family guidance reviewed for this approach and its evidence limits.

Keep the specialist skills detailed. Their writing standards, engineering methods, examples, and checklists are available when the task needs them; they are not all loaded into the default prompt. Model tuning changes how Codex uses this expertise, and does not by itself justify deleting it.

## The work loop

1. Read the applicable repository instructions and establish the requested outcome.
2. Choose the smallest useful plan and a check for completion.
3. Implement a verifiable unit, using independent workers when they save time or improve scrutiny.
4. Check the real result and fix what the evidence disproves.
5. Report what changed, what passed, and any remaining gap. Carry out requested delivery within the authorization already given.

[`brrr-mode`](skills/brrr-mode/SKILL.md) owns this loop. It loads a playbook for the task and uses supporting skills when they earn their cost.

## Useful entry points

| Need | Skill |
|---|---|
| Complete engineering work | [`brrr-mode`](skills/brrr-mode/SKILL.md) |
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
| Write a tutorial, procedure, reference, or explanation | [`technical-writing`](skills/technical-writing/SKILL.md) |
| Keep a reviewable decision trail | [`show-me-your-work`](skills/show-me-your-work/SKILL.md) |
| Improve recurring workflows | [`correct`](skills/correct/SKILL.md), [`reflect`](skills/reflect/SKILL.md), [`no-prose`](skills/no-prose/SKILL.md) |

The full [skill directory](skills/) also contains focused writing, explanation, verification maintenance, and principle skills. [`brrr-help`](skills/brrr-help/SKILL.md) routes by the actual question.

## Playbooks

| Task | Playbook |
|---|---|
| Find facts or explain a cause | [Investigation](skills/brrr-mode/playbooks/investigation.md) |
| Repair broken behavior | [Bug fix](skills/brrr-mode/playbooks/bug-fix.md) |
| Add behavior or change structure | [Feature](skills/brrr-mode/playbooks/feature.md), [Refactoring](skills/brrr-mode/playbooks/refactoring.md) |
| Improve a measurement | [Perf issue](skills/brrr-mode/playbooks/perf-issue.md), [Hillclimb](skills/brrr-mode/playbooks/hillclimb.md) |
| Diagnose a process or profile | [Runtime forensics](skills/brrr-mode/playbooks/runtime-forensics.md), [Trace forensics](skills/brrr-mode/playbooks/trace-forensics.md) |
| Resolve an empirical design question | [Prototype](skills/brrr-mode/playbooks/prototype.md), [Visual parity](skills/brrr-mode/playbooks/visual-parity.md) |
| Author or evaluate a skill | [Authoring a skill](skills/brrr-mode/playbooks/authoring-a-skill.md), [Eval](skills/brrr-mode/playbooks/eval.md) |
| Prepare or track a PR | [Opening a PR](skills/brrr-mode/playbooks/opening-a-pr.md), [Babysit](skills/brrr-mode/playbooks/babysit.md) |
| Carry out authorized delivery | [Shipping](skills/brrr-mode/playbooks/shipping.md), [Autopilot-full](skills/brrr-mode/playbooks/autopilot-full.md) |
| Prepare a queue for later review | [Autopilot-stack](skills/brrr-mode/playbooks/autopilot-stack.md) |
| Sustain or hand off work | [Autonomous run](skills/brrr-mode/playbooks/autonomous-run.md), [Session pickup](skills/brrr-mode/playbooks/session-pickup.md), [Pause safely](skills/brrr-mode/playbooks/pause-safely.md) |
| Plan phased work or reclaim worktrees | [Multi-phase plan](skills/brrr-mode/playbooks/multi-phase-plan.md), [Worktree cleanup](skills/brrr-mode/playbooks/worktree-cleanup.md) |

## Delegation

The parent owns the result. It gives each worker the goal, exact scope, relevant skill paths, constraints, and expected evidence, then reviews the returned work. Separate files or worktrees prevent conflicting edits. Fresh review helps challenge an implementation, even when the workers use the same model.

The files in [`agents/`](agents/) are role briefs to read or pass to a worker. Their filenames do not register custom agent types. When the current Codex surface has no delegation tool, execute the work sequentially and describe the review honestly.

## License

MIT. The original notices are preserved in [LICENSE](LICENSE) and [LICENSE.cursor-team-kit](LICENSE.cursor-team-kit). [UPSTREAMS.md](UPSTREAMS.md) records the source revision and the scope of this adaptation.
