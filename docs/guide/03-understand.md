# Understand the code before changing it

Start with the evidence needed for the requested change. Trace behavior far enough to identify the cause and affected callers, then act. A complete tour of the repository is rarely necessary.

## Investigate a symptom

```text
$brrr-mode investigate why background jobs time out every few hours. give me the evidence and the remaining hypotheses. don't change code yet.
```

The [Investigation playbook](../../skills/brrr-mode/playbooks/investigation.md) respects the requested read-only scope. It separates observations, historical reasons, and current hypotheses.

## Choose the question

| Question | Skill | Evidence |
|---|---|---|
| How does this behave now? | [`how`](../../skills/how/SKILL.md) | Source paths, call flow, and relevant runtime observations |
| Why was it built this way? | [`why`](../../skills/why/SKILL.md) | Commits, PR discussions, issues, and recorded decisions |
| Help me understand the tradeoff | [`teach`](../../skills/teach/SKILL.md) | A connected explanation using current behavior and available history |
| What context did we already establish? | [`recall`](../../skills/recall/SKILL.md) | Supplied notes, current conversation, authorized history, and the shared project record |

```text
$why was the retry limit set to five? does the recorded reason still hold?
```

A missing historical explanation is a valid result. The agent should label its inference rather than invent the author's motive.

## Trace the mechanics, then explain the decision

```text
$how do we dedupe notifications? trace the subscriber lookup and show whether it makes an n+1 query.
```

The answer should connect the entry point, runtime flow, important types, and non-obvious branches to source evidence. When a recent change explains the behavior, follow with `$why` and inspect the commits and discussion. Current code demonstrates what happens; the record may explain why it was chosen.

```text
$teach explain how this PR changes retries. show why the change addresses the cause, and what we traded off against using a queue.
```

Use `teach` when a summary leaves the decision unclear. It should build a connected explanation from the evidence, using a diagram or small example where that makes the mechanism easier to check. A claimed tradeoff should identify the alternative and its consequence.

## Recover prior work

```text
$brrr-mode take over this branch. read the checkpoint and decision log, check what is actually done, and continue without redoing completed work.
```

The [Session pickup playbook](../../skills/brrr-mode/playbooks/session-pickup.md) reconstructs the original goal and resume point. It checks inherited claims against the current files, commit, and available evidence. Old notes can become stale after a rebase or another worker's edit.

History access varies by Codex surface. Supply the relevant transcript or use a scoped connector when it is available. The skills must not invent a transcript location or search unrelated projects to reconstruct context.

```text
$recall use the supplied notes and issue history to catch me up on last week's export work. separate settled decisions from open questions, then read this new bug report.
```

Use `recall` for the topic's available history; use Session pickup to resume a particular unfinished task. Both should expose missing evidence instead of filling the gap with a plausible story.

Next: [Design the change](04-design.md).
