### Opening or updating a PR

Use when PR delivery is part of the task. An existing PR is the default target for changes to that PR; do not open a duplicate.

1. Inspect the working tree, branch, remote head, and applicable repository instructions. Use an isolated branch or worktree when it protects unrelated work. For a stack, base each follow-up on the branch whose change it actually requires. Stage only owned changes.
2. Inspect the diff and run relevant checks. Apply **deslop** or **no-comments** to actual cleanup issues while preserving useful comments and behavior. Keep the patch focused and the commits coherent; do not rewrite shared history merely to obtain a preferred sequence.
3. Publish through the available GitHub tools or authenticated CLI within authorization. Prefer a non-forced update guarded by the observed head. If the remote moved, inspect and reconcile it before retrying. Do not overwrite another writer's work.
4. Follow the repository's PR format and the user's requested detail. Where no format is established, `type(scope): subject` is a useful title shape; name a concrete symbol when it explains the change. A review briefing can use these sections, dropping empty ones:
   - **Why:** the problem and why it matters.
   - **What changed:** the implementation and resulting behavior.
   - **Scope:** affected surfaces and meaningful boundaries.
   - **Tradeoffs:** rejected alternatives a reviewer would reasonably ask about.
   - **Blast Radius:** callers, data, dependencies, or rollout risks affected.
   - **Verification:** checks actually run, observed results, and remaining gaps.
   Keep detailed logs and run histories in linked artifacts where useful, while retaining the evidence needed to assess the change in the body.
5. Use structured tool arguments or a body file so Markdown and shell-sensitive text remain literal. Choose draft or ready status to reflect the task and actual readiness, preserving the user's existing choice. Re-read the PR to confirm branch, head, base, title/body, and state. Opening or updating a PR does not authorize merging or future monitoring.

**Reply:** PR link, change summary, verification, and any pending gate.
