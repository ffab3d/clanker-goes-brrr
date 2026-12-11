### Worktree cleanup

Remove only worktrees whose contents and ownership are understood.

1. Inspect disk use and run `scripts/worktree-audit.sh [-b <base-ref>] [repo-path]`. The audit reads paths from `git worktree list` and reports local state plus PR evidence when `gh` is available. Local merge evidence can be stale; its cleanup bucket is a candidate, not permission.
2. Check each candidate for active workers, processes, worktree ownership, tracked and untracked changes, ignored artifacts, and commits not safely preserved. Use only session information available for this task; do not scan private transcript directories. Reconcile current remote state when needed and permitted.
3. A cleanup request authorizes removing confirmed unused, recoverable worktrees within its scope. If uncommitted content, unique artifacts, or uncertain ownership would be lost, preserve it or present the concrete candidate and reason a decision is required. An untracked file is not automatically disposable.
4. Use `git worktree remove <observed-path>` for the confirmed set. If it refuses, inspect why; do not automatically add `--force` or recursively delete the directory. Clean administrative worktree records only after checking what was removed. Leave branch refs unless their deletion is separately in scope.
5. Re-list worktrees and measure reclaimed space. Broader cache, simulator, or application-state cleanup is a separate task unless the user included it.

**Reply:** removed paths, evidence of recoverability and inactivity, reclaimed space, and held candidates with their specific reason.
