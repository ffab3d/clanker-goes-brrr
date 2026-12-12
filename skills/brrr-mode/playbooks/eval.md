### Eval

Own the experiment design, blinding, execution, and synthesis. Use an experiment when its result can change a workflow or model decision; a mechanical fix does not require the full design below.

For discovery changes, use the [field check](../../../docs/discovery-field-check.md) to measure owner intervention and retained benefit. A successful synthetic exercise cannot establish either on live projects.

#### Protect the comparison

- Give a candidate an organic user request with the task's real requirements, schemas, and examples. Keep evaluation-only labels, hidden grading material, sibling outputs, and the coordinator's preferred answer out of its context.
- Use project-shaped fixture names and paths. Do not inject names such as `candidate-a`, `experiment`, or `judge-results` into the candidate's workspace. Ordinary project tests and required documentation remain part of the task when they would be present in real use.
- Do not tell a candidate that other candidates exist or ask it to list the skills or principles it followed. Grade adherence from available input/tool records and the artifact, not a rehearsed self-report.
- A judge may know it is judging, but receives sanitized output labels and the rubric without model or treatment identities. Keep the scoring scale consistent across the comparison.

#### Run the experiment

1. **Frame and preregister.** Freeze variants, representative tasks, deterministic checks, exclusions, resource budget, and the promote/trim/reject threshold. Pair the proposed variant with an unmodified control on the same task and model. For an edit that might over-trigger, include an unrelated negative-control task. For a bundle of clauses, use a minimal-subset or leave-one-out ablation when that can identify dead weight. Prefer deterministic behavioral checks; use a concrete rubric for subjective dimensions only.
2. **Prepare independent inputs.** Give each run an isolated workspace with the intended variant and ordinary task context. A fresh worker is required for an independent trial. Without one, label a direct execution as a smoke check. Keep control runs from reading treatment files, sibling artifacts, or history that reveals the answer.
3. **Pilot the baseline.** Check that the task is neither so easy that all variants pass nor so hard that none can. Fix a broken fixture or insensitive measurement before spending the run budget. Record any change to the design before restarting the comparison.
4. **Hold conditions fixed.** For prompt changes, vary one instruction or coherent behavior at a time while preserving application, design, and output-contract checks. Hold tasks, tools, context, model, and production reasoning settings fixed within each comparison. Record actual settings when exposed and label unknown values. For this fork's three-model coverage, run the same contract checks on each requested target plus its relevant cases in [model tuning](../references/model-tuning.md). Use only authorized models the runtime actually supports; never silently substitute one and label the target tested.
5. **Account for variance.** Repeat independent trials when stochastic variation could change the decision. Report sample count and spread or repeated-pass rate. A gap inside the observed noise is inconclusive. Use bounded parallel runs with disjoint outputs when available, preserving the same inputs and measurement method.
6. **Grade artifacts.** Run deterministic checks first. When judgment is necessary, have a fresh reviewer score all variants on the same rubric and scale. For a close pairwise result, reverse A/B order in a second pass; treat an order-dependent winner as a tie or uncertainty. Check whether a preference is merely a preference for a longer answer. Skip a judge when the checks already decide the outcome.
7. **Check adherence and contamination.** Use only available, explicitly scoped task-local records to determine which inputs were read. Do not invent transcript paths or scan unrelated chats. Report missing instrumentation. Count every assigned run, including dropouts and non-adherence, before presenting any narrower analysis of runs that followed the protocol.
8. **Read and synthesize.** Inspect every resulting artifact, compare it with the judge's rationale, and investigate disagreements. For prose or judgment, include blinded baseline/variant excerpts so the user can assess quality directly. Recommend retaining, trimming, revising, or rejecting the change; stop once the evidence supports that decision.

**Reply:** question and variants, tasks and actual settings, checks/rubric, per-run results and exclusions, judge status, blinded pairs when useful, limitations, and the promotion decision. Separate a smoke check from evidence across the target deployment models.
