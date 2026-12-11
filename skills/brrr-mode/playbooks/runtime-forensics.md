### Runtime forensics

Diagnose behavior using a live signal and its source.

1. Capture the relevant signal with tools actually available: a CPU profile, heap snapshot, runtime log, or browser trace. Preserve the capture. If access is blocked, report the exact missing capability and analyze available evidence.
2. Reduce the signal to the hot path, retention chain, repeated event, or wait. Delegate large artifact parsing when useful and keep summaries in the main thread.
3. Test the mechanism with a small observation or instrumented development reproduction. Do not hot-patch a production process or mutate user state merely because diagnosis was requested. Report uncertainty when no safe confirmation is available.
4. Map the evidence back to source symbols and explain the causal chain. A diagnosis-only request ends here; an authorized fix continues through **Bug fix** or **Perf issue**.

**Reply:** captured signal, evidence-supported mechanism, source location, confidence, and artifact paths.
