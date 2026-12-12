### Multi-phase or multi-PR plan

Make the plan executable by an owner and auditable from its evidence. A plan-only request ends with the plan. When implementation is already authorized, use planning to organize execution and continue into the next ready unit.

1. Define the outcome and inspect the relevant source. Settle cheap technical unknowns through inspection or a prototype that answers a specific question. Ask only for a material product or preference decision that evidence and the brief cannot settle.
2. Open with what changes, the proposed PR/task identifiers in dependency order, and the dependency graph. Distinguish independent units branching from trunk from units that need a parent's result. Identify the files or artifacts each owner may touch so shared writes are visible before delegation.
3. Give each unit its own section and checkable completion criteria. A useful shape is:
   - Dependencies and owned paths.
   - The single coherent behavior or structural change.
   - Expected observable result and how to reach it.
   - Verification command/scenario and its pass predicate.
   - Relevant migration, compatibility, rollout, or rollback considerations.
   - Unresolved decision or real approval boundary, if one remains.
4. Match evidence to risk. A UI change needs a concrete interaction or rendered-state check; a performance claim needs a metric, probe, pre-change baseline, and failure threshold; a data migration needs representative old/new state and recovery behavior. Use existing checks when they cover the contract. Do not add a live or performance lane to a unit that changes neither.
5. Save a plan file when requested or useful for a substantial run. Keep small plans concise in chat. As execution proceeds, update completed items with evidence and revise dependencies when discoveries change the sequence; do not silently change the intended outcome.

**Reply:** plan path or requested inline plan, unit dependencies and ownership, verification criteria, unresolved choices, and the next authorized action. If implementation is in scope, carry it forward rather than treating the plan as completion.
