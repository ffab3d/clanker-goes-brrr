### Opening or updating a PR

Use when PR delivery is part of the user's task. An existing PR is the default target for changes to that PR; do not open a duplicate.

1. Inspect the working tree, current branch, remote head, and applicable repository instructions. Use an isolated branch or worktree when needed to preserve unrelated work. Stage only owned changes.
2. Inspect the diff and run relevant checks. Use **deslop** or **no-comments** when those passes address an actual issue. Preserve meaningful comments and avoid unrelated cleanup.
3. Commit coherent changes and publish through the available GitHub tools or authenticated CLI, within the user's authorization. Use a non-forced update guarded by the observed head where possible. If the head changed, inspect and reconcile it before retrying.
4. Write a concise title and body explaining why the change is needed, what changes, the resulting behavior, actual verification, and material limitations. Follow the repository's format. Use structured tool arguments or a body file so Markdown and shell-sensitive text remain literal.
5. Choose draft or ready status to reflect the task and actual readiness. Respect the user's existing choice. Re-read the PR to confirm its branch, head, body, and state. Opening or updating a PR does not authorize merging or future monitoring.

**Reply:** PR link, change summary, verification, and any pending gate.
