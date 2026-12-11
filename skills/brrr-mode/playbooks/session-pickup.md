### Session pickup

Resume from the prior task's evidence and current artifact.

1. Read the supplied checkpoint, branch/PR, or explicitly scoped session export. Use Codex's session resume capability when available. Do not invent transcript paths or scan unrelated chats. Summarize large supplied artifacts in a worker only when useful.
2. Recover the goal, latest user corrections, authorized actions, prior decisions, completed steps, and next action. Reconcile them with the current branch, working tree, remote head, and relevant process or CI state.
3. Reuse completed work and evidence whose inputs still match. Inspect a claimed result directly; rerun only where the artifact changed, the evidence is missing, or a remaining risk requires it. Do not restart the task or blindly trust a stale self-report.
4. Route the unfinished portion to the relevant playbook and continue. A status question does not replace the original task. Stop only at its completion condition, the user's explicit stop, or a concrete blocker.

**Reply:** what was inherited, any material drift, the resumed outcome, and remaining gaps.
