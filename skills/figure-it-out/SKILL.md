---
name: figure-it-out
description: "Design and execute a bounded workflow when no narrower playbook fits, scaling planning, verification, and evidence to the task. Use for $figure-it-out, 'figure it out', or a cross-cutting change without an established method."
---

# Figure it out

Define the requested result and a practical route to it, then execute. A plan is the final deliverable only when the user requested planning alone.

## Frame the work

Identify the acceptance criteria, authorized scope, applicable constraints, and observed unknowns. Use an available plan tool or a short checklist when it helps manage dependencies. Communicate the meaningful assumptions and proceed without an extra approval step for work already authorized.

## Choose a method

- Break the work into coherent units based on dependencies and risk. Investigate an uncertainty early when it could invalidate the approach.
- Reuse existing code, tools, and checks. Add scaffolding, a prototype, or a new verification path only when the task needs it. Load a specialist workflow only for a concrete unresolved need.
- Delegate independent slices when it saves time or improves quality. Give writers isolated worktrees or disjoint file and output ownership, with a clear goal and expected evidence. Respect tool availability, concurrency, and the session's model settings. Work sequentially when delegation is unavailable.

## Execute and adapt

Make coherent changes and inspect the resulting artifacts. Verify at points where the result can answer a meaningful question; do not rerun checks after every trivial step. Inspect delegated output and evidence before integrating it, and repeat checks invalidated by that integration.

If a chosen method fails, diagnose the failure and replace self-imposed choices within the original scope. A blocked approach does not by itself make the requested outcome impossible. Preserve user-required methods, real permission boundaries, and existing user work. Complete unaffected parts while resolving the blocker. Ask before changing the required outcome or when a material decision or access requirement remains unresolved.

Keep enough evidence and decision context for the task to be reviewed or resumed. Use the current plan or checkpoint; add a repository audit artifact when the user requests it or the project requires one. Do not create a committed log or new enforcement rule solely to satisfy this workflow.

## Verify and deliver

Check the integrated result against the requested acceptance criteria. Match verification to the changed behavior and its consequences, and honor required repository gates. Stop additional checking when the known risk is covered. An unavailable or inconclusive check is a gap, never a pass.

Deliver the requested result with the important decisions, verification actually performed, and any remaining gap. If blocked, give the concrete failed action or missing capability, completed work, and the next step needed to finish.
