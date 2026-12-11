### Bug fix

Own the reproduced failure through the fix and its verification.

1. Inspect the affected path and reproduce the reported behavior with the available app, CLI, or test driver. Record the input, expected result, actual result, and artifact or command. If the surface is unavailable, identify the exact limitation and use the strongest relevant local evidence without calling it a full reproduction.
2. Narrow the cause with small experiments. Use history through **why** when it can explain a regression. Add temporary instrumentation when needed; remove it after the evidence is captured. Change the hypothesis when evidence rejects it.
3. Choose the smallest fix to the mechanism. Use **architect** for a genuinely unsettled interface. Delegate a bounded investigation or implementation slice when useful under the core Subagents contract.
4. Add a regression test when it captures the failure cheaply and durably. Demonstrate failure before the fix when practical; the test need not be committed as a deliberately failing revision. Do not invent a test for a trivial wording change.
5. Run the relevant checks and repeat the original scenario on the changed artifact. Fix failures caused by the change. A different surface or an inconclusive result remains a stated gap.
6. Inspect the final diff for unrelated edits. Run **Opening a PR** when delivery includes a PR or updating an existing one; otherwise deliver the requested local change.

**Reply:** what failed, the cause, what changed, and the observed verification. Include concise evidence and remaining limits.
