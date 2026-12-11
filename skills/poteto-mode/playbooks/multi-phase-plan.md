### Multi-phase or multi-PR plan

Produce a plan when the user requested a plan. When implementation is already authorized, use planning as a short working step and continue execution.

1. Define the outcome and inspect the relevant source. Settle cheap technical unknowns through inspection or a small experiment. Ask only for a product decision that materially changes the work and cannot be inferred.
2. Divide substantial work into verifiable units. Name dependencies, ownership, affected paths, observable results, and meaningful checks. Independent units can run concurrently; shared writes need an owner.
3. Match checks to each unit's risks. Include UI, performance, or integration verification only where the change makes them relevant. Do not invent mandatory lanes for every PR.
4. Save a plan file only when it helps execution or is the requested artifact. For a small plan, a concise answer is sufficient. Include unresolved decisions and assumptions.
5. If the plan is the deliverable, return it. If the user asked to build or fix, execute the next ready unit and maintain the plan as work proceeds.

**Reply:** the plan or completed implementation, dependencies, verification criteria, and real unresolved choices.
