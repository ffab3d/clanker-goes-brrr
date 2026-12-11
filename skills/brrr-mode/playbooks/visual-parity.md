### Visual parity

Match the user's visual target and verify the actual rendered result.

1. Establish the baseline or supplied reference before changing the implementation. Record relevant viewport, scale, fonts, data, and interaction state. For an exact-parity request, preserve the comparison inputs.
2. Use an existing visual comparison harness when available. Create the smallest useful capture/diff path when needed. Name the comparison criterion; do not silently relax it or alter expected images to hide a regression.
3. Change one coherent component or interaction at a time. Parallelize only independent ownership. Shared primitives need coordinated changes.
4. Capture the changed surface and inspect image differences in matched conditions. Investigate deltas. Exact parity requires the agreed exact result; ordinary visual matching may use a stated tolerance for rendering noise when the user did not demand pixel equality. Never call an inaccessible or unmatched surface verified.
5. Stop when the requested criterion is met. If an external rendering constraint prevents it, show the remaining difference and explain the concrete limit. Deliver the artifact or use **Opening a PR** as requested.

**Reply:** what matched, capture conditions, comparison result, reference paths, and any remaining difference.

#### When the task includes animation

Specify the intended motion and its observable timing, contact, and continuity. Use the project's stack or a suitable tool; WebGL and Blender are examples, not required dependencies. Keep the requested aesthetic, including stylized movement. When physical realism is required, check plausible motion, anatomy, contact, and scene composition; a flat warp of a generated still does not establish those properties.

Inspect the rendered sequence and transitions between frames when the runtime can expose them, not only selected stills. For example, a planted foot should hold contact until the step calls for movement. Check a representative loop or interaction under the same playback conditions. If only still images or source inspection are available, report that coverage and leave motion unverified. Do not add an animation workflow to a static visual task.
