---
name: principle-build-the-lever
description: "Apply to error-prone edits, migrations, analyses, and checks when a small deterministic tool can do or prove the work. The tool gives a reviewer a way to reproduce the result, even for a complex one-off task."
---

# Build the Lever

Build or reuse the tool that does the work or proves its result: a query, codemod, script, generator, or rerunnable check. Repetition is one reason to do this; a complex one-off analysis can also benefit from a result that a reviewer can reproduce.

- Work a representative unit by hand to establish the expected transformation or answer. Run the helper on that unit and compare before applying it broadly. Make retries safe and inspect the resulting diff or evidence.
- Prefer a deterministic transformation to agent fan-out when the rule is mechanical. When judgment requires delegation, give workers the same recipe, verification contract, and explicit file or state boundaries; keep the shared instructions outside their write ownership.
- Build the smallest helper that does or proves the job, using existing tooling when available. A straightforward edit need not grow a script, and a script need not grow a framework.
- Keep the inputs, invocation, and relevant output with a durable helper when future work or review needs them. Preserve it in the requested deliverable when the work outlives the session; a disposable helper can instead leave a checked result.
