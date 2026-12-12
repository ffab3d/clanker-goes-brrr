# Word the prompt

State the result and how to recognize it. Add constraints and evidence already available. Let Codex investigate facts it can obtain itself.

## Include what changes the work

- The goal and a finish condition that can pass or fail.
- A symptom, saved input, log, or source link that narrows the search.
- The evidence needed to trust the outcome.
- Scope such as “read only,” “preserve behavior,” or “open a PR.”
- A review gate when the user specifically wants one.
- The intended audience and required response form when the result is a draft, one-line status, schema, or other constrained output.

State a suspected cause as a hypothesis. Ask for a brief restatement when the source report could mean several things. Do not prescribe a long chain of skills unless the sequence itself matters.

## Fit this model mix

This bundle is maintained for GPT-6.3 Astra, GPT-6 Luna, and GPT-6.1 Terra. Keep the user's selected model. Astra gets a clear outcome with room to choose methods; Luna gets concrete work units and completion checks; Terra's visual and writing tasks get explicit references, audience, and evidence. These choices do not restrict which tasks each model can attempt. See [model tuning](../../brrr-mode/references/model-tuning.md) for sources and comparison cases.

Start with the existing prompt. Try removing redundant broad formatting, coding-style, or frontend rules one at a time. Preserve required conventions, designs, and output formats. Compare the same tasks at the model and reasoning settings actually used; do not assume one model's result transfers to the others.

Keep the technical content of a selected specialist skill. Its examples, writing standards, review questions, and domain methods are part of what the user invokes. Move relevant detail out of the default prompt when appropriate; do not equate that with deleting it from the bundle.

## Load relevant context

Use the current conversation, supplied checkpoint, repository instructions, and authorized project records. `recall` can help recover available context, but no skill should invent access to earlier conversations. Use `how` for mechanics and `why` for recorded intent when those facts affect the change.

## Plan only as far as needed

Name the next verifiable steps. Test an empirical uncertainty with a small experiment. Compare alternatives when the decision is expensive to undo. A routine edit does not need multiple prototypes or a review panel.

For UI alternatives, hold the content, viewport, and interaction state fixed and compare screenshots or recordings. For an API, start with a caller example or tutorial that exposes initialization, normal use, and error handling. For a performance choice, compare equivalent inputs and correctness before timing. These artifacts make a design review concrete.

When the user asks for implementation, continue after planning. When they ask for a plan or an explicit review gate, stop at that deliverable.

## Preserve continuity

“Continue” keeps the original goal, constraints, and authorization. A clarification updates the task. “New task” replaces the objective when that is the user's intent.

For long work, keep a checkpoint with the current branch, completed checks, decisions, blockers, and next action. Reconcile it with live state after a handoff or compaction.

## Before stepping away

Give the finish condition and requested delivery. Use a separate worktree when it prevents conflicting edits. Request a concise decision log for consequential choices and a checkpoint for resumption. A duration is a resource bound, not a definition of success.

The active runtime determines whether work can continue in the background. A skill does not create future wake-ups or bypass an approval requirement.

## Steer in one line

- “The goal is to reproduce the bug. Do not fix it yet.”
- “Run the acceptance check and show the actual result.”
- “Keep the decisions already made and resume the next incomplete step.”
- “Name the unresolved risk before adding more tests.”
