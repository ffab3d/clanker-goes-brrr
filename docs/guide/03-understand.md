# Understand the code before changing it

Start with the evidence needed for the requested change. Trace behavior far enough to identify the cause and affected callers, then act. A complete tour of the repository is rarely necessary.

## Investigate a symptom

```text
$poteto-mode investigate why background jobs time out every few hours. give me the evidence and the remaining hypotheses. don't change code yet.
```

The [Investigation playbook](../../skills/poteto-mode/playbooks/investigation.md) respects the requested read-only scope. It separates observations, historical reasons, and current hypotheses.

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

## Recover prior work

```text
$poteto-mode take over this branch. read the checkpoint and decision log, check what is actually done, and continue without redoing completed work.
```

The [Session pickup playbook](../../skills/poteto-mode/playbooks/session-pickup.md) reconstructs the original goal and resume point. It checks inherited claims against the current files, commit, and available evidence. Old notes can become stale after a rebase or another worker's edit.

History access varies by Codex surface. Supply the relevant transcript or use a scoped connector when it is available. The skills must not invent a transcript location or search unrelated projects to reconstruct context.

Next: [Design the change](04-design.md).
