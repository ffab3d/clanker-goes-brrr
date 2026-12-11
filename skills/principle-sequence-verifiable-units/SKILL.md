---
name: principle-sequence-verifiable-units
description: "Apply to multi-step work (sweeps, migrations, runs of similar edits) and to how you stack commits and PRs. Break work into small units that each end in a verifiable state, check each before the next, and order delivery so the sequence proves itself to a reviewer."
---

# Sequence work into verifiable units

Break dependent work into units whose results can be checked. Use the smallest relevant check before building on a changed contract; independent work may proceed in parallel with clear ownership.

Capture a baseline before a comparison and a failing reproduction before a fix when practical. Keep commits coherent and reviewable. Do not require a deliberately failing commit, a history rewrite, or a full suite after every mechanical edit. Recheck the integrated result for risks the individual checks do not cover.
