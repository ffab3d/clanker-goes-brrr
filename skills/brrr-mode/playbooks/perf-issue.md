### Perf issue

Own the measurement story. Tie the fix to a realistic workload and comparable artifacts; source inspection alone cannot establish a speedup or a performance ceiling.

1. Capture the reported workload and a repeatable baseline on the matching surface. Record relevant data size, state, concurrency, build, and environment. Use **benchmark-checklist** to identify what the number measures and how much it varies.
2. Trace the hot path and form causal hypotheses. If every option tunes the same stage, [follow the next use](../../brrr-discover/SKILL.md). Compare time to the first useful answer and the total work for producers and consumers. Preserve required checks. Try the performance mantras in order, cheapest first:
   1. **Don't do it:** remove work whose result no consumer needs.
   2. **Don't do it again:** reuse a result or avoid duplicate processing.
   3. **Do it less:** reduce frequency, volume, or the number of items touched.
   4. **Do it later:** move nonessential work off the critical path.
   5. **Do it when they are not looking:** use idle time or a phase outside the measured interaction without hiding required work.
   6. **Do it concurrently:** overlap independent work while preserving ownership and correctness.
   7. **Do it cheaper:** improve the remaining algorithm or implementation.
   Stop when an earlier approach meets the target with sufficient evidence.
3. Implement the smallest change justified by the trace. Use **architect** for an unsettled interface and a bounded worker for an independent slice when useful. Inspect the diff, then collect a post-change trace with the same workload and measurement method.
4. Parse and compare the artifacts rather than relying on a headline alone. A trace viewer, a small parser, or JSON loaded into queryable tables can reveal which frames, waits, or allocations changed. Verify completed-work and error counts so a faster failure is not counted as a win.
5. Run correctness checks and assess risks introduced by the optimization. A different surface, easier input, or improvement smaller than measurement noise is inconclusive. Record the limitation instead of claiming success.
6. Cite the measurement and artifact in the delivery or PR. Use **Opening a PR** when requested. For sustained improvement through repeated hypotheses, use **Hillclimb**.

**Reply:** workload and method, baseline, post-fix result and variation, meaningful delta, correctness checks, and artifact paths.
