# Verify the result and deliver it

Use evidence that answers the acceptance question. A build checks compilation; a runtime flow checks behavior. Neither should be presented as proving something it did not exercise.

## State the finish condition

```text
$brrr-mode add json output. preserve the current text output, ensure the json parses, and run both against the sample project. include the results.
```

| Change | Useful verification |
|---|---|
| CLI behavior | Run the actual command, inspect exit status and output |
| UI behavior | Drive the changed flow and inspect the resulting state |
| Parser or migration | Replay representative and failing saved inputs |
| Storage | Read back the value the operation wrote |
| Performance | Compare equivalent runs with a stable workload |
| Documentation | Check the described command, paths, or links that changed |

Record the command or interaction, its result, and the revision or artifact it checked. A check that could not run remains a gap. Do not turn unavailable tooling into a passing verdict.

Choose an inspectable artifact: the failing and passing check, a screenshot or video of the changed flow, the captured trace, or the stored value read back. For exact visual matching, [Visual parity](../../skills/brrr-mode/playbooks/visual-parity.md) freezes the reference and compares equivalent states. For a small diff whose wider effect is uncertain, [blast-radius](../../skills/blast-radius/SKILL.md) identifies and tests the invariant that makes the change safe.

## Keep verification bounded

Start with the smallest checks that cover the changed behavior and the project's required gates. Expand when a result exposes another risk. Stop repeating checks when the same risk is already resolved and the checked artifact has not changed.

After a later code change, recheck what that change invalidates. Do not reuse a verdict from an older head as evidence for a new patch without checking the difference.

## Vet a measured number with benchmark-checklist

```text
$benchmark-checklist vet the export speedup before it goes in the PR.
```

[`benchmark-checklist`](../../skills/benchmark-checklist/SKILL.md) checks the workload, limiter, correctness, comparable tuning, repetition, and end-to-end relevance. Report the sample count and range. A skipped code path or a warm cache can create a misleading improvement; an unresolved comparison is inconclusive.

The seven questions make the measurement review concrete:

1. What limits the result, and what prevents it from being twice as fast?
2. Are both implementations tuned and built comparably to their intended use?
3. Is the result plausible against limits such as bandwidth, core count, or latency?
4. Did either side error, skip work, or produce incorrect output?
5. Does the effect repeat across alternating runs, with a median and range?
6. Does it matter on the end-to-end path the user waits for?
7. Did the relevant work happen inside the timed interval?

Keep the verdict proportional to the evidence: faster, slower, no measurable difference, or inconclusive. A headline percentage without the workload and measurement method is insufficient.

## Create a project verification skill

```text
$create-verification-skill give this app a repeatable way to verify the import flow.
```

[`create-verification-skill`](../../skills/create-verification-skill/SKILL.md) inspects the project for existing launch and control paths, then writes a project skill under `.agents/skills/verify-<app>/`. It should run the resulting instructions once and retain the evidence. A generated file alone is not proof the instructions work.

The generated workflow covers Launch, Doctor, Drive, Evidence, and Cleanup, with helpers where needed and a feature map that names what each journey proves. Its [worked feature map](../../skills/create-verification-skill/references/feature-map-example/) shows the structure. Exercise a complete journey and confirm that evidence survives cleanup. Record ports, data, and other shared resources so parallel instances can be isolated.

If repeated manual driving makes checks brittle, [Build the Lever](../../skills/principle-build-the-lever/SKILL.md) can turn the operation into a small control CLI. Prefer a few useful commands, discoverable help, actionable errors, machine-readable output, and a dry-run path for destructive operations. Seeded data and a repeatable launch command make the same check usable by the next worker.

Keep the feature map aligned with the application using [`maintain-verification-skill`](../../skills/maintain-verification-skill/SKILL.md) when relevant behavior changes. A failing app journey is a product finding; changing the instructions to conceal it is not maintenance.

## Prove a property with a formal verification skill

For overlapping retries, ownership, or a state machine, example tests may miss an important case:

```text
$create-formal-verification-skill check the job lease logic. a job must never have two active owners.
```

[`create-formal-verification-skill`](../../skills/create-formal-verification-skill/SKILL.md) selects a check suitable for the property and language. The result must name the model, assumptions, bounds, and connection to the real code. A pass in a bounded model is not a proof of the whole application.

Show that the check can fail by introducing a scratch change that violates the property, and explain any counterexample in the implementation's terms. Track the covered code and revision. After a refactor, a passing check against a stale model can be misleading; maintenance must reconnect the model to the code and distinguish a modeling error from a product defect.

Use [`maintain-formal-verification-skill`](../../skills/maintain-formal-verification-skill/SKILL.md) after covered code changes. [`statechart`](../../skills/statechart/SKILL.md) makes modeled behavior and proof structure inspectable as diagrams.

For a behavioral statechart, state the reader's invariant, show a violating path when one exists, and verify that path against the real implementation before reporting a bug. For a proof diagram, preserve the distinction between checked steps, unproven gaps, and assumptions or custom axioms.

## Open the PR

```text
$brrr-mode open the PR with a focused diff and verification evidence in the description.
```

The [Opening a PR playbook](../../skills/brrr-mode/playbooks/opening-a-pr.md) checks the branch, diff, and actual test results before creating the requested PR. Its description explains the problem, change, resulting behavior, and material limitations.

## Track or land a PR

The [Babysit playbook](../../skills/brrr-mode/playbooks/babysit.md) reads current checks and review state, handles authorized repairs, and reports what remains. A status question calls for status; it does not silently authorize unrelated writes or merging.

```text
$brrr-mode check PR 123. what's blocking it?
```

The [Shipping playbook](../../skills/brrr-mode/playbooks/shipping.md) handles an instruction to merge or land. It checks current evidence and repository gates for the revision being delivered. Keep the user's existing authorization; ask only for a genuinely missing decision or an enforced approval.

For stacks, verify the dependencies and deliver in the order they require. A green check on a parent does not establish that a changed child is ready. A future task or wake-up also requires an actual scheduling capability; the skill file itself does not provide one.

Land only a contiguous verified sequence from the base. If a parent is blocked, a ready descendant must wait; otherwise it would bring the unverified dependency with it. Reconcile checks, approvals, and mergeability with each current head before acting. Updating a PR branch or making it mergeable does not itself mean the PR was merged.

Next: [Continue long work](07-overnight.md).
