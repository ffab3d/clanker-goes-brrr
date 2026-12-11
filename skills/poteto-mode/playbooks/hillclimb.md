### Hillclimb

Improve one measurable result without losing correctness.

1. Ground the metric in a realistic workload. Define the target, direction of improvement, correctness constraints, and any user-specified run or resource budget. Use a sensible bounded experiment when no budget was given; do not invent a mandatory minimum iteration count.
2. Build or reuse a repeatable measurement command and check its sensitivity with **benchmark-checklist**. Record baseline, variation, work completed, and errors. Freeze the workload and measurement method before comparing changes.
3. Keep a task-scoped decision log: hypothesis, change, before/after, relevant checks, kept/reverted, and evidence path. Read the latest state before a new attempt.
4. Test one causal hypothesis at a time. Delegate independent attempts only with isolated state. Measure with the same method and run the relevant regression gate. Keep a change only when its effect is supported and behavior remains correct; revert only that attempt's edits otherwise.
5. When attempts stall, question the common premise or switch the mechanism under investigation. Repeating an unchanged experiment is not progress. Stop when the target is established, the agreed budget is exhausted, or the remaining possibilities require a real new decision or capability. State an unmet target honestly.
6. Deliver accepted changes and evidence, using **Opening a PR** when requested. Use **Autonomous run** for a sustained execution mechanism that actually exists in this session.

**Reply:** metric, workload, baseline and final result with variation, accepted changes, attempted alternatives, and remaining limit.
