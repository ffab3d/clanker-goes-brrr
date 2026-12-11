---
name: principle-sequence-verifiable-units
description: "Apply to multi-step work (sweeps, migrations, runs of similar edits) and to how you stack commits and PRs. Break work into small units that each end in a verifiable state, check each before the next, and order delivery so the sequence proves itself to a reviewer."
---

# Sequence work into verifiable units

Break dependent work into units whose results can be checked. Use the smallest relevant check before building on a changed contract; independent work may proceed in parallel with clear ownership.

In a sweep or migration, give each meaningful unit a bracket: establish the known-good state, apply one coherent change, run the relevant check, then build on the result. The bracket still matters when a tool performs the edits; a successful tool exit does not prove the transformed contract. Group mechanical edits that share one useful check rather than rerunning a full suite after every line.

Order the evidence so a reviewer can follow the cause: baseline before treatment, failing reproduction before fix when practical, removal of obsolete paths before a dependent reshape. Keep commits coherent and reviewable; a deliberately failing commit or history rewrite is not required to show that sequence. Recheck the integrated result for risks the individual checks do not cover.
