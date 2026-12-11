### Autopilot-full

Own an authorized queue from implementation through its agreed delivery state.

1. Record the queue, the outcome for each item, dependencies, and authorized actions. Include merge only when the user has authorized it. A plan-only request remains a plan. Keep items outside the queue out of scope.
2. Assign one owner per independent PR or artifact. Use available Codex workers with disjoint paths or isolated worktrees. Record the owner, branch, expected base, current head, checks, and next action in the task checkpoint. If worker slots or isolation are unavailable, process the queue sequentially.
3. Each owner implements, verifies, and prepares its PR through **Opening a PR**. Keep independent changes off the same mutable branch. Stack only actual dependencies. Integrate and inspect the owners' artifacts; a summary does not prove a result.
4. Review according to risk. A fresh worker can check behavior or a disputed implementation independently. Use a full panel only when its perspectives resolve different material questions. After a fix or rebase, recheck what changed; do not restart an entire review program for a wording edit.
5. Drive each PR to its agreed state with **Babysit**. For authorized merges, use **Shipping**. Before any merge, reconcile the verified artifact with the current head/base and required checks. A green check does not supply missing authority or a required approval. Never weaken a gate to finish the queue.
6. Use **Autonomous run** for continuation and checkpoints. Monitor workers by their actual progress and artifacts. Resume or replace a stalled worker after determining what state it owns; do not start a second writer on the same files while the first may still run.
7. On a user stop, stop new work and propagate the stop to active workers. Preserve a clear checkpoint and report any action already in flight.

**Reply:** each item's artifact or PR link, current state, observed verification, completed merges if any, and concrete remaining work.
