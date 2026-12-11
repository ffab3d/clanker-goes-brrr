# Design the change

Settle the decisions that would be expensive to undo. Most routine changes can follow an existing pattern; unfamiliar ownership, interfaces, or behavior deserve a focused design pass.

## Choose the right amount of scrutiny

| Need | Approach |
|---|---|
| Name ownership, types, and caller usage | [`architect`](../../skills/architect/SKILL.md) |
| Compare independent solutions to one brief | [`arena`](../../skills/arena/SKILL.md) |
| Cover independent packages or checks | [`swarm`](../../skills/swarm/SKILL.md) |
| Challenge a concrete diff | [`interrogate`](../../skills/interrogate/SKILL.md) |
| Settle an observable uncertainty | [Prototype playbook](../../skills/brrr-mode/playbooks/prototype.md) |
| Coordinate several dependent changes | [Multi-phase plan](../../skills/brrr-mode/playbooks/multi-phase-plan.md) |

## Settle the caller's view

```text
$architect design the import pipeline. start from how callers use it and who owns retry state.
```

A useful design names the state, its owner, the boundary, and the observable contract. Prototype only the open questions that could change the decision.

## Compare attempts when the decision warrants it

```text
$arena compare two cache key formats. show how each handles invalidation and schema changes, then recommend one.
```

Each attempt gets the same goal and evaluation criteria, with its own output location. The parent reads the results and verifies the selected approach. Fresh workers can bring different perspectives while inheriting the same Codex model. The [Astra, Luna, and Terra adjustments](../../skills/brrr-mode/references/model-tuning.md) change the brief's emphasis while retaining these shared criteria; comparing designs does not require changing models.

A separate judge must actually be a separate worker. If the current surface cannot delegate, run the alternatives sequentially and disclose that the comparison came from one agent.

## Ask reviewers to prove a finding

```text
$interrogate review this branch. don't change code. keep findings that show a real bug or behavior regression.
```

A reviewer should name the affected path and show a reproducible failure or a concrete logical counterexample. An unsupported concern stays a question. The parent owns triage and any repair.

Evaluate user criticism by the same evidence. Investigate uncertainty, explain a conclusion that remains supported, and acknowledge and correct an actual error. A challenge is a reason to check the work, not to agree automatically or defend the original answer regardless of the result.

## Keep plans executable

A plan names the next useful steps and how each will be checked. For implementation requests, planning is part of the task and work continues into execution. When the user explicitly asks for a plan or a review gate, honor that boundary.

```text
$brrr-mode plan the parser migration as small verifiable PRs. stop after the plan so I can review the sequence.
```

Do not create a large plan, a design panel, and a prototype for every simple edit. Add a step only when it resolves a real uncertainty or required gate.

Next: [Build and clean](05-build-and-clean.md).
