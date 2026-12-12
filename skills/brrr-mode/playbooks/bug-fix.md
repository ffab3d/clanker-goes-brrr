### Bug fix

Own the failure through a causal explanation, the smallest supported fix, and verification of the original scenario. A speculative guard that might help is a hypothesis, not proof of a fix.

1. Reproduce the reported behavior on the matching surface using an available app, CLI, service, or test driver. Record input, environment, expected result, actual result, and the artifact or command. If the trigger is intermittent, tighten conditions, synthesize the suspected trigger, or instrument it. If access prevents reproduction, identify the exact limitation and distinguish local evidence from a full reproduction.
2. Trace the affected subsystem and form competing causal hypotheses. Use **why** for regression history when it can narrow the search. Choose each experiment to eliminate the largest remaining part of the hypothesis space: bisect revisions or inputs, disable one suspected source, or observe state at the relevant boundary. Instrument unclear state and read the actual output. Confirm the surviving mechanism before designing a broad fix.
3. When evidence refutes a hypothesis, remove the changes it motivated. Preserve unrelated user work. Avoid accumulating retries, guards, or fallback paths whose benefit was never demonstrated.
4. Plan the smallest correction to the mechanism. If the fix itself requires an open design choice, use [discovery](../../brrr-discover/SKILL.md) before committing to a shape. Use **architect** when an interface or ownership decision is genuinely unsettled. Delegate a bounded investigation or implementation slice when useful, with the repro and evidence included in the brief.
5. Add a regression test when it captures the failure cheaply and durably. Show that it fails against the old behavior and passes with the fix. **tdd** supplies the failing-test-first cadence when appropriate; an expensive integration scenario need not become a new unit test, and history need not contain a deliberately failing commit.
6. Repeat the original scenario on the changed artifact and run the relevant checks. A unit test on a different surface does not prove that the reported bug disappeared. Fix regressions caused by the change, inspect the final diff, and deliver through **Opening a PR** when requested.

If a verified fix leaves observable recurring work, apply the discovery handoff guidance. Check for an existing shortcut before suggesting new behavior.

**Reply:** what failed, the root mechanism, what changed, and failing-then-passing evidence from the original scenario. Include the relevant command/output excerpt or artifact, plus any remaining reproduction limit.
