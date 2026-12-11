### Refactoring

Own the behavior contract while changing the structure. A feature adds behavior and a bug fix corrects it; keep either separate from a structural change unless the task includes both. Use **figure-it-out** for a large cross-cutting migration.

1. Pin the relevant behavior before moving structure. Reuse an existing behavioral test, snapshot, recorded scenario, or equivalence probe when it captures the contract. For a material uncovered risk, capture a focused characterization first. A clean type check or lint run alone is not a behavior pin.
2. Name the structure that is missing and the target module layout, types, ownership, or call graph. Explain which branching, duplicated state, or reader burden it removes. Keep an already-clear local shape. Use **architect** when the target interface remains unsettled.
3. Subtract obsolete code and references where the evidence supports it. A wrapper, validator, or compatibility path may carry a real contract; identify that contract before removing it. Avoid adding an abstraction merely to make the diff look redesigned.
4. Move in small behavior-preserving steps with the pin available throughout. For an API reshape, inventory callers, migrate the in-scope consumers, and remove the old API when compatibility is not required. Search strings, configuration, docs, generated references, and back-references as well as typed call sites. Spot-check renames against the actual files.
5. Delegate independent mechanical moves with exact paths, names, preserved behavior, and disjoint ownership. Inspect the integrated diff and preserve other workers' changes.
6. Prove equivalence on the relevant artifact. Useful techniques include comparing old/new outputs for the same fixtures, replaying a recorded baseline, checking persisted-state compatibility, or driving the same live scenario before and after. Investigate differences; do not update a snapshot merely to hide a behavior change.
7. Assess the structural gain: fewer layers to trace, clearer ownership, less hidden mutable state, or a smaller supported API. Drop speculative parts that add cost without that benefit. Keep commits coherent and deliver through **Opening a PR** if requested; do not rewrite shared history for cosmetic sequencing.

**Reply:** the structural change, preserved contract, behavior pin and equivalence evidence, concrete reader/maintenance benefit, and any separate behavior issue discovered.
