# Prompts worth copying

Use the actual paths, symptoms, and checks. `$skill` is the local Codex CLI/IDE invocation; use the offered picker or a full skill path in another surface.

## Understand

- `$brrr-mode investigate <symptom>. separate evidence from hypotheses. don't change code yet.`
- `$in-your-own-words restate the underlying issue in <report>.`
- `$how explain <subsystem>, then use $why to check the recorded reason for <choice>.`
- `$recall use this checkpoint and the linked issue to recover where <task> stands.`
- `$teach explain how this change fixes the cause and what evidence supports it.`
- `$sharpen write the onboarding guide for <service>.` Return a better prompt; the writing task starts when requested.
- `$reframe <what I am building>.` Identify the useful technical concepts and rewrite the description in those terms.

## Build

- `$brrr-mode reproduce <symptom> with <fixture>, fix the cause, and rerun the same check.`
- `$brrr-mode add <behavior>. preserve <existing behavior> and verify both.`
- `$brrr-mode move <code> into one module with no behavior change. compare results on <fixtures>.`
- `$brrr-mode <operation> takes <time> on <fixture>. profile it and measure the effect of the fix.`
- `$brrr-mode reproduce <report> with the project's verify-<app> skill. check whether it still fails on main, then fix and capture the same flow after the change.`
- `$brrr-mode diagnose this <profile or trace>. map the measured work to source paths. don't change code yet.`

## Design and review

- `$arena compare two approaches to <decision> using <acceptance criteria>. recommend one from the results.`
- `$swarm check each package under <directory>. assign disjoint scopes and return one report with gaps.`
- `$interrogate review this branch. don't edit code. keep findings that demonstrate a real bug or behavior regression.`
- `$brrr-mode plan <migration> as small verifiable PRs. stop after the plan for review.`
- `$benchmark-checklist vet <measurement> before reporting it.`
- `$brrr-mode prototype alternatives for <uncertain design> under the same conditions. show the result of each and the decision it supports.`
- `$architect design <shared API> from its caller example. show initialization, a typical operation, and error handling before settling its internal structure.`
- `$create-formal-verification-skill check <property> in <module> when <operations> interleave or retry. report assumptions, bounds, and a counterexample if it fails.`

## Write and explain

- `$technical-writing write <document> for <audience>. it should help them <task>; preserve <project conventions>.`
- `$unslop this draft. keep its evidence and intended voice; remove vague attributions, empty transitions, and repeated conclusions.`
- `$bro` restates the previous explanation in plain words without losing its important qualifications.

## Deliver or resume

- `$brrr-mode open the PR with the focused diff and verification evidence.`
- `$brrr-mode check PR <number>. what's blocking it?`
- `$brrr-mode land this stack after the required checks pass.`
- `$brrr-mode continue from the checkpoint. preserve the original acceptance checks and verify current branch state.`
- `$brrr-mode prepare these changes as verified PRs. I will merge them.`
- `$brrr-mode pause safely and record the next concrete action.`

## Improve the workflow

- `$reflect propose the smallest useful change based on what slowed this task.`
- `$correct agents keep making <repeated mistake>. use the recorded examples to fix the cause.`
- `$no-prose audit instructions under <scope> and remove what duplicates the code or existing checks.`
- `$ketchup tell me what changed in this conversation and what still needs my decision.`
- `$show-me-your-work audit <decision trail>. identify weak evidence, discarded approaches, and the decisions that deserve attention.`
