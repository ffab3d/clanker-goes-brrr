# Task checkpoint

Use this shape for work that spans many steps, a handoff, or an interruption. Keep one note per task in a persistent workspace location, such as `notes/poteto/<task>.md`, or the project's existing task store. Avoid temporary directories for the only copy. Store no credentials or private transcript dumps. Respect the project's rules about committing task notes.

```markdown
# <task>

## Outcome and authority
Requested result and observable completion condition:
Authorized actions and explicit exclusions:
Latest user corrections or decisions:

## Current artifact
Repository/worktree or artifact path:
Branch and observed head SHA, if relevant:
PR or remote artifact URL, if relevant:
Uncommitted edits and their owner:

## Evidence
Completed unit | command/action | result | artifact/head | log/reference

## Decisions
Decision that affects remaining work | reason/evidence

## Remaining work
Concrete unfinished steps and current blocker, if any:
Active workers/processes, ownership, and how to resume them:
Next action:
```

On resume, reconcile this note with the live artifact. Preserve prior decisions and valid results, but do not assume the branch, CI, or running process is unchanged. Record newly observed drift and continue from the remaining work. A checkpoint records progress; it does not authorize actions or promise that the execution environment stays alive.
