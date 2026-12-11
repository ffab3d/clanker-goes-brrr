### Worktree and simulator cleanup

Remove only scoped state whose contents, ownership, and recoverability are understood. An audit bucket is advice, not deletion authority.

1. Snapshot disk use, for example with `df -h` on the affected volume, then run `scripts/worktree-audit.sh [-b <base-ref>] [repo-path]`. The audit reads paths from `git worktree list`; use those observed paths rather than guessing a directory layout. Pass the actual PR base when it differs from the remote default. The script reports local state and PR evidence when `gh` is available; local refs may be stale.
2. Check each candidate for active workers/processes, ownership, tracked and untracked changes, ignored artifacts, and commits not safely preserved. A sibling worktree may belong to a nested worker even when its name is absent from a task summary. Use only session information available for this task, and reconcile remote state when needed and permitted. Do not scan unrelated private transcript directories.
3. Classify candidates with reasons. Hold work in use, tracked edits, untracked or ignored unique artifacts, open PR work, and uncertain ownership until it is preserved or resolved. An untracked file is not automatically disposable. A cleanup request authorizes removing confirmed unused, recoverable worktrees within scope; present a concrete decision when otherwise-unpreserved content would be lost.
4. Remove the confirmed set with `git worktree remove <observed-path>`. If it refuses, inspect why before doing anything stronger. Do not automatically add `--force` or recursively delete the directory. Clean administrative records only after checking what was removed. Leave branch refs unless their deletion is separately in scope.
5. Re-list worktrees and measure reclaimed space on the same volume. Report what remains held and the exact reason.

#### Other large reclaimers, when included in the request

On a supported macOS environment, simulator state may outweigh worktrees. Inventory devices, testing clones, and runtimes with the available `xcrun simctl` commands before selecting unused items. `xcrun simctl delete unavailable` targets unavailable devices; testing-device sets and old runtimes need their own inventory and ownership check. Do not turn a cleanup into a blanket deletion of active simulators or user data.

Build output such as Xcode DerivedData, old device-support data, and package caches for pnpm, uv, brew, or yarn can be candidates when their regeneration cost and use are understood. Find the actual cache location through the installed tool; preserve caches the user asked to keep and distinguish regenerable output from project or application state. Broader cache/simulator cleanup stays out of scope unless requested.

**Reply:** before/after disk use and reclaimed space, removed paths and recoverability evidence, and a reason for each held candidate.
