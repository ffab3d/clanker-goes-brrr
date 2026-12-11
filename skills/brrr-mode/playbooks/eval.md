### Eval

Use an experiment when its result can change a workflow or model decision. A mechanical wording change does not need a full benchmark.

1. Define the question, variants, representative tasks, completion checks, and decision threshold before running. For prompt changes, vary one instruction or coherent behavior at a time; retain application, design, and output-contract checks. Prefer deterministic checks; reserve a short rubric for subjective quality.
2. Give each run an isolated task directory and the context the application or user would supply, including real schemas and examples. Keep hidden grading answers, variant labels, sibling outputs, and grading material out of the worker's context. A fresh worker is required for an independent trial; if unavailable, label a direct run as a smoke check.
3. Run a small representative case first. Hold tasks, tools, context, model, and production reasoning settings fixed while comparing prompt variants. Record actual settings when exposed and label unknown values. For this fork's three-model coverage, run the same contract checks on each requested target plus its relevant cases in [model tuning](../references/model-tuning.md). Use only model choices the user authorized and the runtime supports; never silently substitute a different model and label the target tested. Add trials only when variability could change the decision.
4. Check the actual artifacts first. When judgment is necessary, give a fresh reviewer unlabeled outputs and the rubric. For close pairwise calls, reversing output order can reveal position bias.
5. Use available task-local tool records to check which inputs were read; do not invent or scan transcript locations. Report unavailable trace evidence and failed or incomplete runs. Do not silently drop inconvenient results.
6. Read the resulting artifacts yourself, compare against the original goal, and decide whether to retain, revise, or reject the change. Stop once evidence is sufficient for that decision.

**Reply:** what was compared, actual checks and results, limitations, and the decision. Avoid claiming general performance from a small smoke check.
