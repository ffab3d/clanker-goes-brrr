---
name: figure-it-out
description: "Design an auditable playbook when no narrower one fits: a large migration, an ambitious multi-part change, or work a human reviews after stepping away. Scales rigor to the task, runs a hypothesis loop, and logs decisions. Use for $figure-it-out or 'figure it out'."
---

# Figure it out

When the task matches no playbook, design one. Write a short sequence of verifiable units, then execute it. Planning supports the requested outcome; do not stop after delivering a plan unless the user asked for a plan only.

## Start

Use the available plan tool for genuinely multi-step work; otherwise keep a brief checklist in the task checkpoint. Read only the principles needed for the current decision. Continue authorized work after planning.

## Phase A: Frame

Ground first, then commit. Don't start the run until you can state:

- The definition of done as a falsifiable predicate (the **prove-it-works** principle skill).
- Scope, including concrete units and observed blockers. Do not invent effort estimates when the work has not been measured.
- The checks needed for the actual risk. High blast radius gets stronger evidence; reversible local changes get proportionate checks. Required repository gates still apply.

Briefly communicate the framing and proceed within the authorization already given. Record a checkpoint before compaction or handoff. Ask only for a material missing decision or a real permission boundary.

## Phase B: Design the workflow

Decompose into atomic, independently-landable units. Sequence riskiest-unknown-first. Scaffold and verification come before features (the **foundational-thinking** principle skill).

- Reuse the smallest existing check that proves the target behavior. Capture a baseline when comparison matters; build a new harness only when the current ones cannot expose the relevant failure.
- For consequential design uncertainty, use the **architect** skill and a bounded comparison when needed. Skip it for mechanical work whose shape is already concrete. A second arena over a settled design is over-engineering (the **laziness-protocol** principle skill).
- Decide what fans out. Parallelize only across seams, and give each writer an isolated worktree or disjoint files and output paths (the **separate-before-serializing-shared-state** principle skill). Respect the available concurrency and inherit the session's Codex settings. Without delegation, run the slices sequentially.
- Write the designed phase list down. That list is what the human reviews.

Then execute the design. Track its units in the current plan or checkpoint. Run each under the Phase C loop discipline, and weave the Phase D log through them, a row as each step lands, rather than saving the whole trail for the end.

## Phase C: Run the loop

Each unit is an experiment. State the hypothesis, make the smallest change, measure against the predicate on the real artifact, keep it if it advanced, revert it if it didn't. Apply the **sequence-verifiable-units** principle skill, verifying each unit before starting the next instead of batching checks at the end.

- Verify by inspecting the artifact, never a self-report. When something passes too easily, suspect the observation method before the system.
- Inspect delegated work and its evidence. Use an independent reviewer when the risk warrants one and the session supports delegation. If a worker games the gate, reject that result and tighten the verification contract. If the gate itself is wrong, fix the gate in its own change rather than routing around it.
- A verdict is VERIFIED, NOT VERIFIED, or INCONCLUSIVE. Inconclusive is not a pass. Don't hide a negative.

## Phase D: Keep the audit trail

Log the run via the **show-me-your-work** skill. figure-it-out's work is usually ambitious enough to commit the trail so the reviewer can read it in the PR. The trail plus the diff is what lets the human come back and trust the work.

## Phase E: Verify and hand back

Check the integrated result against the Phase A predicate on the relevant real artifact. Stop additional checking once the known risk and required gates are covered. If blocked, record the exact failed command or missing capability, completed work, and next action. Encode any recurring correction as a gate, a lint rule, a check, or a script (the **encode-lessons-in-structure** principle skill).

**Reply:** the playbook you designed, the rigor level and why, the decision-trail path, what's verified against the predicate, and what's still open.
