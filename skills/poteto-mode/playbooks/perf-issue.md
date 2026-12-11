### Perf issue

Tie the fix to a meaningful measurement.

1. Capture the reported workload and a repeatable baseline on the relevant surface. Use **benchmark-checklist** to identify what the number measures and its variability.
2. Trace the hot path and test causal hypotheses. Try avoiding unnecessary work, avoiding repeated work, reducing it, deferring it, overlapping it, and finally making it cheaper. Stop exploring once the requested target is established with sufficient evidence.
3. Implement the smallest justified change. Use **architect** for an unsettled interface and a bounded worker for an independent slice when useful. Inspect the diff and collect a comparable post-change result.
4. Check correctness and the performance risk introduced by the change. Do not claim a speedup from source inspection, an easier workload, increased errors, or a gap smaller than the measurement noise.
5. Deliver the change with the workload, method, baseline, new result, and limits. Use **Opening a PR** when the task includes PR delivery.

For sustained improvement against a target, use **Hillclimb**.

**Reply:** baseline, result, meaningful delta, correctness checks, and artifact references.
