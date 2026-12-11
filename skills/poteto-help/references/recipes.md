# Prompts worth copying

Use the actual paths, symptoms, and checks. `$skill` is the local Codex CLI/IDE invocation; use the offered picker or a full skill path in another surface.

## Understand

- `$poteto-mode investigate <symptom>. separate evidence from hypotheses. don't change code yet.`
- `$in-your-own-words restate the underlying issue in <report>.`
- `$how explain <subsystem>, then use $why to check the recorded reason for <choice>.`
- `$recall use this checkpoint and the linked issue to recover where <task> stands.`
- `$teach explain how this change fixes the cause and what evidence supports it.`

## Build

- `$poteto-mode reproduce <symptom> with <fixture>, fix the cause, and rerun the same check.`
- `$poteto-mode add <behavior>. preserve <existing behavior> and verify both.`
- `$poteto-mode move <code> into one module with no behavior change. compare results on <fixtures>.`
- `$poteto-mode <operation> takes <time> on <fixture>. profile it and measure the effect of the fix.`

## Design and review

- `$arena compare two approaches to <decision> using <acceptance criteria>. recommend one from the results.`
- `$swarm check each package under <directory>. assign disjoint scopes and return one report with gaps.`
- `$interrogate review this branch. don't edit code. keep findings that demonstrate a real bug or behavior regression.`
- `$poteto-mode plan <migration> as small verifiable PRs. stop after the plan for review.`
- `$benchmark-checklist vet <measurement> before reporting it.`

## Deliver or resume

- `$poteto-mode open the PR with the focused diff and verification evidence.`
- `$poteto-mode check PR <number>. what's blocking it?`
- `$poteto-mode land this stack after the required checks pass.`
- `$poteto-mode continue from the checkpoint. preserve the original acceptance checks and verify current branch state.`
- `$poteto-mode prepare these changes as verified PRs. I will merge them.`
- `$poteto-mode pause safely and record the next concrete action.`

## Improve the workflow

- `$reflect propose the smallest useful change based on what slowed this task.`
- `$correct agents keep making <repeated mistake>. use the recorded examples to fix the cause.`
- `$no-prose audit instructions under <scope> and remove what duplicates the code or existing checks.`
- `$ketchup tell me what changed in this conversation and what still needs my decision.`
