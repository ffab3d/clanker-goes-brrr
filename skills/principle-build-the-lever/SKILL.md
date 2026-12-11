---
name: principle-build-the-lever
description: "Apply to any non-trivial work, not just bulk work: edits, migrations, analyses, checks. Build the tool that does it or proves it (codemod, script, generator, or a skill your subagents follow) instead of working by hand. The tool is the artifact a reviewer can rerun."
---

# Build the Lever

Use deterministic tools for repeated or error-prone work. Reuse an existing script, query, codemod, or check before building a new one. Create the smallest helper only when it reduces error or makes important evidence reproducible.

Prove a helper on a representative unit before applying it broadly, and make retries safe. A couple of clear edits need no new framework or committed script. Keep the helper when future work benefits; otherwise the checked result can be the deliverable.
