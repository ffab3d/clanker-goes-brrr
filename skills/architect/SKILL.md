---
name: architect
description: "Sketch types, signatures, and module boundaries before a consequential design locks in, then stay involved as implementation tests the shape. Use for $architect, 'architect this', or 'design this'."
---

# Architect

Identify the decision, required outcome, and constraints. Inspect the relevant callers, ownership boundaries, and existing patterns. Reuse a suitable design already established in the project.

When the shape is unresolved, sketch contrasting designs in types, function signatures, and module boundaries before filling in implementation. Walk a representative call, update, and failure through each. Compare the designs using these questions:

- Does each piece of state have a clear owner, and are its mutation and lifetime visible?
- Does each operation have a coherent path, or do callers choose among competing mechanisms for the same task?
- How much does a caller need to know about another module's representation, ordering, or lifecycle?
- Where do errors, retries, and concurrent updates go? Which existing contracts and compatibility promises must survive?
- Does the design remove repeated workarounds, or merely add another adapter around them?

Choose the shape with clear ownership, a small burden on callers, and an implementation cost justified by the task. Repeated workarounds are evidence to revisit the shared design; an isolated local change does not require a full-system redesign. Keep the sketches current when implementation reveals a mistaken assumption, and propagate the decision through affected types and callers.

Use the [arena](../arena/SKILL.md) workflow when independent candidates would help settle the question. Stop exploring once the evidence supports a choice. Explain its tradeoffs and continue implementation when that is already part of the request; return the design when design is the requested deliverable.
