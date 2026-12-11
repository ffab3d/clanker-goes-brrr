---
name: figure-it-out
description: "Design and execute an auditable workflow when no narrower playbook fits, using explicit completion criteria, hypotheses, verification, and a decision trail. Use for $figure-it-out, 'figure it out', or a cross-cutting change without an established method."
---

# Figure it out

Own the workflow as well as the result. Design a sequence of verifiable units, then execute it. A plan is the final deliverable only when the user requested planning alone.

## Phase A: Frame

State the completion condition as an observable predicate: the old scenario now passes, migrated consumers use the new interface, the required output matches its reference, or the named queue reaches its authorized state. Record scope, relevant units, dependencies, and observed unknowns. Distinguish an estimate from measured work.

Choose rigor by consequence. A hard-to-reverse migration or high-blast-radius change needs stronger gates and recovery evidence than a local reversible edit. Name the artifact or check that provides that rigor rather than merely promising more care. Use an available plan tool or a written phase list for substantial work, communicate meaningful assumptions, and continue within existing authorization.

## Phase B: Design the workflow

- Decompose into coherent units that can be inspected and verified independently where possible. Investigate the riskiest uncertainty before building dependents on it.
- Reuse the repository's verification path. When comparison matters, capture the pre-change baseline so the check can show old versus new. Build a missing harness before a risky transformation only when existing evidence cannot protect the relevant contract.
- Name the data/interface shape and prerequisites. Use **architect** for consequential unsettled design, or a bounded **arena** comparison when alternatives can change the decision. Do not reopen an already-settled design merely to fill a phase.
- Decide what can fan out. Give writers isolated worktrees or disjoint files/output paths, explicit inputs, a done condition, and the evidence to return. A branch name alone does not isolate a working directory. Respect available concurrency and inherit supported session settings; run sequentially when delegation is unavailable.
- Write the phase list and ownership/dependencies where the run can be resumed. The list is a working artifact, not a new approval gate for execution already requested.

## Phase C: Run the hypothesis loop

For each meaningful unit, state the hypothesis, make the smallest justified change, inspect the real artifact, and measure against its completion condition. Keep a change that advances the goal; remove only that attempt's unsupported edits when evidence rejects it. Verify at points where the result can answer a question before building further assumptions on top. Do not rerun an unchanged check after every trivial edit.

Use explicit evidence states: **VERIFIED**, **NOT VERIFIED**, or **INCONCLUSIVE**. An unavailable check or a self-report is not a pass. If a result passes suspiciously easily, check whether the observation actually exercises the requirement.

Inspect delegated artifacts and their receipts. Use an independent reviewer when the risk and runtime support it. If work satisfies a weak gate while missing the actual requirement, repair the verification contract and reassess the result. If the gate itself is wrong, explain and fix the gate within scope rather than bypassing it.

When a chosen method fails, diagnose and replace self-imposed choices within the original scope. Preserve user-required methods, real permission boundaries, and other people's work. Complete unaffected units while resolving the obstacle. Ask before changing the required outcome or when a material decision/access requirement remains unresolved.

## Phase D: Keep the decision trail

For a substantial or unattended run, keep the canonical decision trail through **show-me-your-work**, following that skill's format. Record hypotheses, meaningful changes, observed outcomes, and keep/revert decisions as they happen rather than reconstructing them at the end. Link detailed measurements or an experiment ledger as evidence, and keep the next action in the checkpoint. Commit a repository audit artifact when requested or required by the project; otherwise keep it in the task's supported artifact location.

## Phase E: Verify and deliver

Check the integrated result against Phase A on the relevant product, data, or output, including checks invalidated by integration. A collection of passing unit results does not by itself prove the whole outcome. Honor required repository gates and stop optional checking once known risks are covered.

Deliver the result, designed workflow and meaningful choices, verification evidence, and decision-trail location when used. If blocked, identify the concrete failed action or missing capability, completed work, and the next step needed. A recurring lesson can justify a scoped structural improvement, but this workflow does not require inventing a new gate for every correction.
