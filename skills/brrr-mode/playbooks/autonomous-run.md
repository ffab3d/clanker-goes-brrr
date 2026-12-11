### Autonomous run

Define done and drive to it within the authorized scope and the current runtime.

1. State a checkable exit condition and any user-specified time, cost, or iteration limit. Keep the requested outcome visible throughout the run.
2. Choose the actual continuation mechanism. During the active session, use tool process/session handles or bounded status checks and collect their results. For future wakeups, use an available scheduling facility only when authorized. See [Codex runtime](../../../docs/codex-runtime.md). Never promise that a background process will wake the agent after the session ends.
3. Each iteration makes the smallest change justified by new evidence, checks the relevant result, and keeps or reverts only its own changes. Resolve prerequisites; avoid expanding into unrelated maintenance.
4. Update a task checkpoint at meaningful boundaries using [the checkpoint shape](../references/checkpoint.md). Record workers and process handles, the current artifact, evidence, and next action.
5. Continue while useful permitted work remains. An obstacle created by your chosen approach calls for another supported approach within scope. Recheck a failing premise rather than repeating denied operations or unproductive polling. A missing permission, inaccessible dependency, exhausted agreed budget, or unresolved product decision can be a real blocker; finish independent work before reporting it. Obtain agreement before substituting another outcome or weakening the exit condition.
6. Stop when the exit condition is observed, the user stops the run, or a concrete blocker prevents further progress. Do not relax the condition or describe queued work as complete.

**Reply:** the goal, completed result, meaningful attempts, final evidence, and any unfinished portion or active process.
