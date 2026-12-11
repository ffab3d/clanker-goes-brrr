### Pause safely

Use when the user asks to pause or the runtime cannot continue. A checkpoint during ongoing work is not a reason to stop.

1. Stop starting new units. End the current operation at a safe boundary, preserve partial work, and tell active workers to pause. Record any operation still in flight.
2. Record current branch/artifact identity, owned edits, decisions, checks, remaining work, and next action using [the checkpoint shape](../references/checkpoint.md). Put the note in a persistent task-scoped workspace location, not only in a temporary directory.
3. Preserve the actual artifacts. Commit or push only within existing authorization and only owned files. Do not sweep unrelated changes into a WIP commit, force-push, or publish something merely to make the pause durable.
4. Report exactly what is saved locally, committed, or remote. If the environment is ephemeral and persistence is unavailable, say what cannot survive and provide a recoverable handoff through an available permitted surface.

**Reply:** checkpoint location, artifact state, unfinished work, and the first action on resume.
