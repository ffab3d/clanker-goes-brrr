### Eval

Use an experiment when its result can change a workflow or model decision. A mechanical wording change does not need a full benchmark.

1. Define the question, variants, representative tasks, completion checks, and decision threshold before running. Prefer deterministic behavioral checks; reserve a short rubric for subjective quality.
2. Give each run an isolated task directory and only the context a user would supply. Keep expected answers, variant labels, sibling outputs, and grading material out of the worker's context. A fresh worker is required for an independent trial; if unavailable, label a direct run as a smoke check.
3. Run a small representative case first. Compare variants on the same task and configured model. Vary models only when the user requested it and the runtime supports those choices. Add trials only when variability could change the decision.
4. Check the actual artifacts first. When judgment is necessary, give a fresh reviewer unlabeled outputs and the rubric. It need not use another provider. For close pairwise calls, reversing output order can reveal position bias.
5. Use available task-local tool records to check which inputs were read; do not invent or scan transcript locations. Report unavailable trace evidence and failed or incomplete runs. Do not silently drop inconvenient results.
6. Read the resulting artifacts yourself, compare against the original goal, and decide whether to retain, revise, or reject the change. Stop once evidence is sufficient for that decision.

**Reply:** what was compared, actual checks and results, limitations, and the decision. Avoid claiming general performance from a small smoke check.
