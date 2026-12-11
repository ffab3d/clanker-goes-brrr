### Shipping

Land only authorized, verified changes and confirm the remote result.

1. Confirm the user's merge scope, target repository, PRs, and intended base. Use the connected GitHub tools or an already authenticated `gh` CLI. Inspect each current head, diff, checks, review requirements, and unresolved threads.
2. Tie evidence to the code that would land. Use a fresh verifier for material risk when available; label self-review accurately otherwise. Existing results can carry forward when their inputs are unchanged. Recheck affected behavior after changed code, dependency, conflict resolution, or base state; a patch-id match alone is insufficient.
3. Resolve failures caused by the change and honor required reviews and repository gates. Do not disable checks, forge an approval, or merge around a blocked dependency. Prepare everything possible before reporting an actual missing approval.
4. Land dependencies bottom-up, one at a time. A dependent PR waits for its prerequisite. Verify the base before each merge so a child does not accidentally merge into an obsolete parent branch. Retarget or rebase only owned branches within the granted scope; never overwrite another writer's work.
5. Use a merge operation guarded by the observed head SHA when supported. Re-read state immediately before a tool that cannot enforce this precondition, and verify afterward. If the head moves, inspect the new change before proceeding. Enable auto-merge only when the user authorized that delivery path.
6. Confirm the remote PR reads merged into the intended base. A queued merge, scheduled merge, or successful request is not a completed merge. Use bounded checks or the available continuation mechanism while waiting. Stop at the authorized queue's ceiling.

The optional `scripts/watch-pr/watch-pr --queued-stack --stack-prs <bottom,...,top>` reports a fixed GitHub queue when Bun and `gh` are available. It reads state; it neither grants merge authority nor replaces required review.

**Reply:** what merged, target base, verification evidence, the links checked, and any queued or blocked remainder.
