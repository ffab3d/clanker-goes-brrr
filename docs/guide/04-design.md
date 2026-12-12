# Design the change

Settle the decisions that would be expensive to undo. Most routine changes can follow an existing pattern; unfamiliar ownership, interfaces, or behavior deserve a focused design pass.

## Choose the right amount of scrutiny

| Need | Approach |
|---|---|
| Find work that could disappear before deciding on an interface | [brrr-discover](../../skills/brrr-discover/SKILL.md) |
| Name ownership, types, and caller usage | [`architect`](../../skills/architect/SKILL.md) |
| Compare independent solutions to one brief | [`arena`](../../skills/arena/SKILL.md) |
| Cover independent packages or checks | [`swarm`](../../skills/swarm/SKILL.md) |
| Challenge a concrete diff | [`interrogate`](../../skills/interrogate/SKILL.md) |
| Settle an observable uncertainty | [Prototype playbook](../../skills/brrr-mode/playbooks/prototype.md) |
| Coordinate several dependent changes | [Multi-phase plan](../../skills/brrr-mode/playbooks/multi-phase-plan.md) |

## Follow the work past the ticket

Before choosing the shape, ask what someone still has to do if the requested fix works perfectly. Follow one concrete example. In an empty project, sketch a plausible first use and keep the assumption reversible.

Suppose an operator must compare two similar jobs over the phone. Walk through a lost reply, a deliberate repeat and an unrelated job. Which references should sound related, and which two must still resolve to exactly the same record? Try a second desk with overlapping labels. The [spoken reference example](../../skills/brrr-discover/references/recognize.md) shows why a useful display name and a durable identifier can have different jobs.

Keep discovery small. If the person already has a working shortcut, use that evidence. If the distinction is settled by a current contract, stop. A good decision may remove a question, reuse a capability or leave the code unchanged.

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

The comparison should explain why a base was selected, which useful ideas came from other attempts, and how the combined result was checked. Read the actual candidates before combining them; a judge's score does not establish that their interfaces or assumptions are compatible.

Use `swarm` when workers should cover different things:

```text
$swarm check every package under packages/ against its check.sh. give each package one owner and return the results, missing checks, and blocked slices.
```

An arena compares solutions to the same brief. A swarm partitions coverage or runs declared race arms. For a race, name the selection rule before seeing the results; for coverage, account for every slice, including failures and dropouts.

## Resolve design questions with prototypes

```text
$brrr-mode prototype two settings layouts behind one switcher. use the same content and viewport, drive both, and capture screenshots so I can compare them.
```

Prototypes can test behavior, algorithms, and timing as well as appearance. Put them in a scratch directory or isolated worktree, keep the test conditions comparable, and record which uncertainty each attempt resolves. A prototype should be cheap enough to discard; carry forward the evidence and selected design deliberately.

For a shared API, write its first useful caller or a short tutorial before filling in the implementation:

```text
$architect design the config package from a caller's example. show initialization, a typical read, and a failure path, then use a prototype to test the uncertain boundary.
```

This exposes awkward ownership, required ceremony, and error handling early. Use [technical-writing](../../skills/technical-writing/SKILL.md) when the tutorial itself is a deliverable. A repeated workaround during implementation is evidence to revisit the boundary, rather than preserve a design merely because it came first.

## Ask reviewers to prove a finding

```text
$interrogate review this branch. don't change code. keep findings that show a real bug or behavior regression.
```

A reviewer should name the affected path and show a reproducible failure or a concrete logical counterexample. An unsupported concern stays a question. The parent owns triage and any repair.

Keep rejected findings and their disproofs inspectable when they affect the decision. For an abstract design, test the uncertain premise with a prototype before demanding runtime proof of code that does not yet exist.

Evaluate user criticism by the same evidence. Investigate uncertainty, explain a conclusion that remains supported, and acknowledge and correct an actual error. A challenge is a reason to check the work, not to agree automatically or defend the original answer regardless of the result.

## Keep plans executable

A plan names the next useful steps and how each will be checked. For implementation requests, planning is part of the task and work continues into execution. When the user explicitly asks for a plan or a review gate, honor that boundary.

```text
$brrr-mode plan the parser migration as small verifiable PRs. stop after the plan so I can review the sequence.
```

Each planned PR needs its dependencies, changed boundary, behavior to preserve, and a check the next worker can execute. A behavior-preserving migration may intentionally retain an existing bug until a separately scoped fix; name that condition so an incidental cleanup does not invalidate the comparison.

Do not create a large plan, a design panel, and a prototype for every simple edit. Add a step only when it resolves a real uncertainty or required gate.

Next: [Build and clean](05-build-and-clean.md).
