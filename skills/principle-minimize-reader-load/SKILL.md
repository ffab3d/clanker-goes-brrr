---
name: principle-minimize-reader-load
description: "Apply when reviewing or shaping code that is hard to trace. Examine layers between question and answer, and hidden or mutable state the reader must hold in mind."
---

# Minimize Reader Load

Reader load has two axes: layers to trace between a question and its answer, and hidden or mutable state to hold in mind. Reducing one can worsen the other, so inspect the actual path and state ownership together.

- **Collapse empty layers.** A one-caller wrapper, adapter with one implementation, or pass-through method is a candidate when it only forwards and forces another jump. Keep it when it supplies a useful domain name, contract, dependency boundary, or test seam. Caller count is a clue, not proof.
- **Shrink mutable scope.** Prefer a returned value to an unnecessary mutation, a local to an unnecessary field, and instance ownership to module or global state when the lifetime permits. Keep updates near the code that owns them. Preserve caches and lifecycle state that serve a real contract.
- **Derive instead of synchronizing.** If two values must always move together, calculate one from the authoritative value when practical. An independently updated copy makes the reader track an extra invariant.
- **Name the invariant once.** Give it a clear owner or representation, then make its consumers readable without rediscovering the same rule. Follow the repository's naming and abstraction conventions.

Ask a reader to trace "where does X come from?" and "what can change X?" through the affected code. If the answer requires unrelated jumps or hidden history, address that specific layer or state relationship within the requested scope.
