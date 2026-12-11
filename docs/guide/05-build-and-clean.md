# Build the change and clean the diff

Build a verifiable unit, check it, then continue. Keep the original finish condition visible while making local decisions.

## Describe the task by its evidence

| Task | Example prompt |
|---|---|
| Bug | `$brrr-mode this command emits two records after a retry. reproduce it, fix the cause, and verify.` |
| Feature | `$brrr-mode add a --json flag. preserve the existing text output and verify both forms.` |
| Refactor | `$brrr-mode move parsing into one module. record the current output and prove behavior is unchanged.` |
| Performance | `$brrr-mode startup takes 1.8s on this fixture. profile it and show the measured effect of the fix.` |

The matching [playbook](../../skills/brrr-mode/playbooks/) supplies the useful sequence. For sustained work on one metric, the [Hillclimb playbook](../../skills/brrr-mode/playbooks/hillclimb.md) holds the measurement method fixed while testing hypotheses.

A hillclimb needs a baseline, a metric, correctness constraints, and a stopping condition. Test one hypothesis at a time, retain measured improvements, and discard changes that do not help without touching unrelated work. Use [benchmark-checklist](../../skills/benchmark-checklist/SKILL.md) to check that the workload, timing boundary, and comparison are valid before trusting the number.

When the requested outcome is a diagnosis, choose the source of evidence explicitly:

| Evidence available | Route | Expected result |
|---|---|---|
| A running process with a leak, CPU spin, or visual glitch | [Runtime forensics](../../skills/brrr-mode/playbooks/runtime-forensics.md) | Instrumented observations and a testable cause |
| A saved profile or trace | [Trace forensics](../../skills/brrr-mode/playbooks/trace-forensics.md) | Attribution from the measured work to source paths |

```text
$brrr-mode read this startup profile. show where the time goes and which source paths own it. diagnose only; don't change code yet.
```

## Use a failing check when it helps

[`tdd`](../../skills/tdd/SKILL.md) starts with the smallest test that fails for the intended reason. A saved input and the real CLI can be stronger evidence than a large mocked test setup. Do not invent tests for low-impact wording or formatting changes just to satisfy a ritual.

For TypeScript changes, [`typescript-best-practices`](../../skills/typescript-best-practices/SKILL.md) gives concrete forms for boundary parsing, exhaustive variants, and domain types. Use the parts relevant to the code being changed.

## Clean the patch you actually changed

[`deslop`](../../skills/deslop/SKILL.md), [`control-cli`](../../skills/control-cli/SKILL.md), and [`control-ui`](../../skills/control-ui/SKILL.md) are bundled here. There is no separate skill package to install for those steps.

Before delivery, inspect the diff for dead compatibility paths, unsupported guards, redundant comments, and unrelated changes. Keep cleanup within the task's scope. Use [`unslop`](../../skills/unslop/SKILL.md) or [`technical-writing`](../../skills/technical-writing/SKILL.md) for a concrete writing need, retaining the user's style and required document format.

When drafting a PR description, release note, or message for another audience, use internal working context to inform the draft. The [Terra adjustment](../../skills/brrr-mode/references/model-tuning.md) makes the audience, purpose, source facts, and required form explicit. Include the facts and explanation the recipient needs; keep unrelated debugging history and instructions to the agent out of the intended message.

For visual work on Terra, retain the supplied reference and relevant viewport or interaction state, observe the current surface, and inspect the result after acting. A visual task still needs the same truthful verification as a coding task; inaccessible or unobserved behavior remains a gap.

[`no-comments`](../../skills/no-comments/SKILL.md) uses the [Comment Sicko brief](../../agents/comment-sicko.md) for a focused review. Preserve legal notices, useful public contracts, and proven constraints. A reviewer's dislike of a comment is not evidence that the constraint or suppression can safely be removed.

These skills have different jobs. `deslop` removes unjustified code and local inconsistencies; `no-comments` asks whether a comment explains a real constraint or hides a design problem; `unslop` checks concrete prose patterns; `technical-writing` supplies document structure and instruction clarity. Their detailed checklists belong in those skills and remain available when selected.

```text
$unslop the README changes. keep the technical meaning and citations, but remove stock transitions and the repeated conclusion.
```

When a comment records a constraint, prove the constraint before replacing it with a type, test, or lint. When it describes a workaround in code we own, inspect whether the structure can make that workaround unnecessary. Keep uncertain external requirements until the evidence resolves them.

## Continue through the outcome

A partial implementation, a green build, or a worker's report is a milestone. Compare it with the requested result, perform the remaining authorized work, and hand back a concrete outcome. If a real blocker remains, identify what failed and the smallest missing capability or decision.

Next: [Verify and ship](06-verify-and-ship.md).
