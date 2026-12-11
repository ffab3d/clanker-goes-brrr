---
name: no-comments
description: "Review comments and suppressions in a scoped diff, remove redundant ones, and encode supported constraints when a small implementation change is justified. Use for $no-comments or a comment cleanup before review."
---

# No comments

Use the caller's files or diff, otherwise the current diff against the base branch including uncommitted changes. Keep this pass proportional to the change.

1. Read the [Comment Sicko brief](../../agents/comment-sicko.md). If delegation is available, give a fresh reviewer that path, the exact scope, and an explicit no-edits instruction. Inherit the session model. Otherwise perform the review directly and say no independent reviewer ran.
2. Validate each finding against the code and the reason the comment exists. Remove comments that merely repeat obvious code, stale descriptions, or dead commented-out code. Preserve license notices, public API documentation, necessary protocol explanations, and supported operational or correctness constraints.
3. Inspect lint and type suppressions individually. Remove one only after fixing the underlying issue or proving the suppression is unnecessary with the relevant check. Ambiguity is a reason to investigate or keep a constraint, never permission to erase it.
4. Prefer a small type, assertion, or behavior check when it expresses a real constraint better. Make that implementation change only within the task's authorized scope. Leave useful explanatory text when no mechanical check captures its reason. Report a larger redesign as follow-up rather than widening a comment cleanup.
5. Review the final diff and run the checks affected by any code or suppression change. A prose-only cleanup does not need a new test suite. Report the meaningful deletions, preserved constraints, implementation changes, and remaining uncertainty.
