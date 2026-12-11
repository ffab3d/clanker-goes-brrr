### Autopilot-stack

Run **Autopilot-full** through verified PRs, without merging or enabling auto-merge. Include this boundary in owner briefs, checkpoints, and any continuation prompt.

1. Record each PR's base and actual dependency. Independent changes branch from trunk; a dependent change bases on the required parent branch. Keep one owner for each PR and identify the intended landing order.
2. Reconcile the stack root with trunk and each child with its parent. A new lower head may require restacking dependents; inspect that effect before updating owned branches. Preserve concurrent changes and existing publication authority.
3. Carry verification according to **Shipping**. A matching patch-id is useful evidence of an unchanged patch, but changed parent behavior, dependencies, conflicts, or check configuration can invalidate a result. Rerun the affected checks against the actual new head/base.
4. Stop when each requested PR is reviewable and meets the stated verification bar, or report its concrete gap. Hand back current head/base SHAs, dependency order, verdicts, and evidence. After the handoff, do not continue background pushes without an instruction to resume.

**Reply:** each PR with its dependency, current head/base, observed checks and verifier result, plus what remains for the user or a later shipping task.
