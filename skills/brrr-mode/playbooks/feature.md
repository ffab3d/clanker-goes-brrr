### Feature

Own the design, integration, and proof of the requested behavior. Delegate bounded implementation when it helps, while keeping one owner for tightly coupled code.

1. State the observable outcome and constraints. Trace the affected subsystem, callers, and existing conventions before choosing a shape. Resolve routine choices from the source. If a choice remains open, follow a successful use one step further with [discovery](../../brrr-discover/SKILL.md) before naming the types. Pass the deciding example to implementers.
2. Name the data model and its organizing structure before substantial logic: a state machine for mutually exclusive lifecycle states, a table or registry for a family of operations, or a typed domain model for repeated shape assumptions. Use **architect** for an unsettled interface, and **arena** when competing implementations can expose a meaningful tradeoff.
3. For work with dependencies or multiple owners, record a throughput checkpoint:
   - **Blocking first steps:** schema, shared API, environment, or baseline work needed before other slices can start.
   - **Independent workstreams:** disjoint files, services, or artifacts that can proceed concurrently.
   - **Shared mutable state:** split ownership where possible; serialize writes where an invariant really requires it.
   - **Smallest safe decomposition:** which work stays together and why. A small single-owner change can keep this reasoning inline rather than creating a separate checklist.
4. Give each delegate exact source paths, owned files, the chosen data/interface shape, constraints, success criteria, and the evidence to return. Follow the core Subagents contract and inherit supported session settings. One coupled feature or migration keeps one owner; that owner may fan out after its blocking phase. Parent-level parallel work is best for independent artifacts such as audits, investigations, or competing experiments.
5. Implement in coherent, verifiable units. Inspect the actual worker diff. Re-ground upstream-derived code against its source, update affected consumers of shared primitives, and check each changed integration. Refresh the ownership checkpoint when a phase changes the dependency structure.
6. Exercise the requested behavior on the matching surface. Unit tests can prove branch behavior; the app, CLI, service, or integration driver establishes the user-visible result. Add meaningful regression coverage and run affected repository gates. Wrong-surface or inconclusive evidence remains a gap.
7. Review contested design choices with **interrogate** when needed. Update affected documentation, keep commits coherent, and deliver through **Opening a PR** when PR delivery is in scope. Continue authorized implementation and verification rather than returning an initial patch for redundant approval.

**Reply:** what now works, the design and tradeoffs, useful ownership/dependency decisions, verification, and remaining gaps. A comparison table is useful when alternatives drove the design.
