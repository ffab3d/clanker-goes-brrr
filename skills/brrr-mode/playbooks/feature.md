### Feature

Deliver the requested behavior through implementation and inspection.

1. State the observable outcome and the constraints that affect it. Trace the relevant code and reuse its conventions. Resolve routine choices from the source rather than waiting for the user.
2. Settle the data and interface shape before substantial implementation. Use **architect** or a small prototype only where a real design question remains.
3. Split independent work by file or artifact ownership. Delegate useful slices under the core Subagents contract; keep tightly coupled edits together. Use **arena** only when comparing alternatives can change the decision.
4. Implement a small verifiable unit at a time. Update affected callers and dependencies together. Inspect worker diffs and integrate their actual artifacts.
5. Exercise the requested behavior on the relevant surface and run checks for the changed risks. Cover meaningful new behavior with tests where appropriate. Fix discovered regressions and stop adding checks once the outcome is sufficiently established.
6. Update affected documentation and deliver the artifact. Use **Opening a PR** when the task includes PR delivery. Do not return an initial implementation for approval while authorized execution and inspection remain.

**Reply:** what now works, material choices, verification, and any remaining gap.
