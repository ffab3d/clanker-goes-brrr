### Refactoring

Improve structure while preserving the agreed behavior.

1. Identify the behavior and interfaces that must remain stable. Reuse existing behavioral coverage; add a focused characterization test or before/after probe only for a material uncovered risk.
2. Name the simpler target structure. Use **architect** for interface changes, and relevant principle skills when a design choice needs more depth. Avoid adding layers where the current shape is already clear.
3. Remove dead code and redundant indirection. Move in small units; migrate callers and remove obsolete APIs together when compatibility is not part of the requirement. Search strings, configuration, docs, and generated references as well as typed callers.
4. Delegate independent mechanical edits with explicit file ownership when useful. Preserve other workers' changes and inspect the integrated diff.
5. Compare observable behavior with the baseline and run affected checks. Use a broader equivalence harness only when the size or risk of the change warrants it. Investigate differences rather than masking them.
6. Deliver the simpler result, using **Opening a PR** if requested. Do not rewrite shared history merely to obtain an ideal commit sequence. Report unrelated bugs separately unless they block this outcome.

**Reply:** the structural improvement, the preserved contract, the evidence, and any intentional behavior change requiring a different scope.
