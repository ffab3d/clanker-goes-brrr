### Autopilot-stack

Run **Autopilot-full** through verified PRs, without merging.

1. Record each PR's base and its actual dependency. Independent changes branch from trunk; dependent changes can stack on the required parent branch.
2. When a lower PR changes, inspect its effect on dependents. Update owned branches only within authorization, preserve other writers' work, and rerun checks affected by the new head or base. A matching patch-id alone does not prove behavior on a changed dependency.
3. Stop when the requested PRs are reviewable and verified to the stated bar, or report a concrete blocker. Hand back the PRs with current head SHAs and evidence. Do not enable auto-merge.

**Reply:** the dependency order, each PR's observed state and verification, and what remains for the user or a later shipping task.
