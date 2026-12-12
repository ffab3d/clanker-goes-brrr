### Prototype

Use a cheap experiment to resolve a design or behavior decision. A prototype is the deliverable when the user asks for one; otherwise it is a step toward the requested implementation. Mark disposable code as disposable.

1. Name the decision and the observation that can settle it: layout, interaction, density, timing, behavior, or architectural approach. If the shape is already clear, proceed through **Feature** without manufacturing a prototype.
2. Use supplied references and project requirements. When the design space is open, gather relevant prior art and summarize useful themes, palettes, layouts, or interaction patterns. Explore materially different directions, including a cheap alternative that tests the initial premise. If the options share a premise, use one [precedent with a counterexample](../../brrr-discover/SKILL.md) to challenge it. Ask for a consequential preference only when the brief and evidence cannot settle it.
3. Use the smallest environment that preserves the behavior being judged. A scratch HTML/CSS/JS page or short script may answer an isolated question; use the actual application when its framework, data, design system, or interactions affect fidelity. Keep experiments isolated from unrelated work. Spend effort on the decision, without prematurely building production abstractions.
4. Put visual alternatives behind one labeled switcher, such as buttons or a keypress, when that makes side-by-side comparison easier. Use the same data, viewport, and interaction state. For a behavioral experiment, give each variant the same inputs and measurement method.
5. Inspect the actual surface. Capture each relevant visual state and drive the interaction; record output, timing, or render behavior for an empirical question. The observation can be the test for a throwaway experiment. Follow [Visual parity](visual-parity.md) when matching a reference or evaluating motion.
6. Present the alternatives, evidence, tradeoffs, and a recommendation. State what the experiment cannot establish. If implementation is authorized and the decision is settled, continue through **Feature** or **architect**; do not substitute a prototype for the requested finished behavior.

**Reply:** the decision, variants explored, matching captures or observed output/timing, recommendation, artifact location, and the next authorized action.
