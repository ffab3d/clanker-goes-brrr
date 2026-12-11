### Visual parity

Own equivalence to the user's visual target and verify the actual rendered result. For pixel-exact parity, the preserved baseline is the specification; visual resemblance by eye is insufficient.

1. Establish the baseline or supplied reference before migration. Capture the relevant state matrix, such as default, empty, loading, error, focused, or expanded states. Record viewport, scale, fonts, data, and interaction state so before and after are comparable. No capture means no claim that its state matches.
2. Reuse an existing screenshot/diff harness when available, or create the smallest useful capture path. State the criterion before making changes. Exact parity requires the agreed exact result; ordinary visual matching may use a stated rendering-noise tolerance when the user did not demand pixel equality.
3. Preserve the comparison's integrity. Do not edit expected images, relax thresholds, bypass the harness, or change the exercised state to make a regression disappear. If the reference itself appears wrong, show the discrepancy and resolve that requirement rather than silently replacing it.
4. Migrate one coherent component or interaction at a time. Parallelize independent ownership; coordinate or migrate shared primitives before consumers that depend on the new shape.
5. Capture and diff in matched conditions. Investigate pixel deltas using the rendered surface and source, then repeat the relevant capture after a correction. For an exact target, a remaining nonzero difference fails the agreed criterion unless the user changes it. An inaccessible or unmatched surface remains unverified.
6. Stop when the requested criterion is met. If an external rendering constraint prevents it, show the remaining difference and concrete limit. Deliver the artifact or use **Opening a PR** for a safe component batch when requested.

**Reply:** components or states checked, baseline/capture locations and conditions, the diff result for each, and remaining differences.

#### When the task includes animation

Specify the intended motion and its observable timing, contact, and continuity. Use the project's stack or a suitable tool; WebGL and Blender are examples, not required dependencies. Keep the requested aesthetic, including stylized movement. When physical realism is required, check plausible motion, anatomy, contact, and scene composition; a flat warp of a generated still does not establish those properties.

Inspect the rendered sequence and transitions between frames when the runtime can expose them, not only selected stills. For example, a planted foot should hold contact until the step calls for movement. Check a representative loop or interaction under the same playback conditions. If only still images or source inspection are available, report that coverage and leave motion unverified. Do not add an animation workflow to a static visual task.
