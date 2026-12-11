---
name: principle-guard-the-context-window
description: "Apply when context is filling up: large outputs, long files, repeated reads, fan-out planning. Route bulk to subagents; keep summaries in the main thread, not raw payloads."
---

# Guard the Context Window

Load context for the current decision. Search first, read the relevant range, and keep bulk logs in an artifact with a concise summary. Do not force a full repository map or principle catalog into every task.

Size phases to the context they consume: files to inspect, output volume, intermediate state, and coordination overhead. Split a large sweep at a boundary where the result can be summarized and verified. Cap an unproductive investigation by the question it must answer, rather than accumulating more output without a decision.

Delegate independent, noisy analysis when tools and task structure support it. Maintain a compact checkpoint for long work: outcome, authorization, decisions, artifact identity, evidence, remaining work, and next action. Reconcile it with live state after compaction or resume. Preserve completed work rather than re-reading and re-testing everything.
