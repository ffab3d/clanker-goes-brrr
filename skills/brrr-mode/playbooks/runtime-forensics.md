### Runtime forensics

Diagnose behavior using a live signal and its source.

1. Capture the signal that matches the symptom with tools actually available: a CPU profile for a spinning process, a heap snapshot for a leak, event/runtime logs for a repeated action, or a browser trace for a rendering glitch. Record the workload and process/build identity and preserve the capture. If access is blocked, report the exact missing capability and analyze available evidence.
2. Reduce the artifact to the load-bearing finding: the function holding CPU time, the retainer chain from a leaked object to a GC root, the loop firing without input, or the thread blocked on a specific wait. Delegate large artifact parsing when useful; return the reduced finding with sample/frame/node references rather than a raw dump.
3. Test the mechanism with a small observation or instrumented development reproduction. For example, count a suspected scheduler callback, correlate allocation/retention with an action, or compare the trace with that action absent. A supported debugger or CDP facility can observe a development process without a full rebuild; use only its actual API and authorized scope. Do not hot-patch production or mutate user state merely because diagnosis was requested. Report uncertainty when safe confirmation is unavailable.
4. Map the evidence back to source symbols and explain the causal chain. A diagnosis-only request ends here; an authorized fix continues through **Bug fix** or **Perf issue**.

**Reply:** captured signal, evidence-supported mechanism, source location, confidence, and artifact paths.
