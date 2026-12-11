---
name: no-comments
description: "Review comments and suppressions in a scoped diff, remove redundant ones, and encode supported constraints when a small implementation change is justified. Use for $no-comments or a comment cleanup before review."
---

# No comments

Use the caller's files or diff, otherwise the current diff against the actual base branch including uncommitted changes. Keep this pass proportional to the change. A comment cleanup does not authorize changing required behavior or broadening a refactor.

## Review and validate

1. Review the scoped comments directly, or use a fresh reviewer when an independent pass improves coverage and delegation is available. Read the [Comment Sicko brief](../../agents/comment-sicko.md) and give a worker that path, the exact scope, and an explicit no-edits instruction. Inherit the session model. Claim independent review only when it ran; the brief is not a registered agent type.
2. Classify findings as **remove**, **keep**, **review**, or **design**. Remove obvious narration, proven stale descriptions, dead commented-out code, and banners that add nothing. Keep legal notices, public API contracts, necessary protocol explanations, and links or rationale for constraints code cannot express. A useful explanation of why code exists is different from a paraphrase of what it does.
3. Validate each claim against nearby code and its actual use. For thin `IMPORTANT`, `do not remove`, or workaround explanations, trace the named symbol or use [why](../why/SKILL.md) when history can settle it. A design finding names an exact symbol and a problem present today; a hypothetical future edit is not evidence of a current defect.
4. Preserve an unverifiable external-rule comment unchanged. Report the claimed dependency, platform, vendor, or protocol rule and the source still needed. Ambiguity is a reason to investigate or keep a constraint, never permission to erase it.
5. Inspect lint and type suppressions individually, including any the reviewer missed. Read the rule and affected code. Remove a suppression only after fixing the underlying issue or proving it unnecessary with the relevant check. A justified exception to a faulty or inapplicable rule can remain with its reason.

## Act on accepted findings

Reject scope escapes, application edits from a read-only reviewer, unsupported deletions, and findings that treat intentional behavior as a defect. Revert only rejected edits introduced by this cleanup. If a flawed report leaves a real coverage gap, give one focused retry or complete the check yourself; leave unresolved findings open and continue accepted work.

Fix a trivial accepted problem directly: remove a dead path, drop an unused parameter, use the supported API, or choose a clearer name. When an accepted set needs a new data shape or boundary, use [architect](../architect/SKILL.md) to sketch it before implementing. Apply only the smallest justified root-cause change within scope. The root-cause and first-principles skills do not authorize widening that scope.

Prefer a type, assertion, behavior test, or existing gate when it expresses a supported constraint better. Respect actual ownership or approval requirements, including constraints about exact wording. Complete authorized encoding, verify it, and remove only text made redundant by that enforcement. Keep useful rationale and any unenforced constraint; do not delete it because an encoding was unavailable or not authorized. Report larger redesigns as follow-up.

## Verify and report

Review the final diff and run checks affected by code or suppression changes. A prose-only cleanup does not need a new test suite. Report meaningful removals, kept or restored comments, accepted design changes, encodings and their evidence, and unresolved `review` findings. Include a deletion count when useful, without treating it as a target. Preserve the user's required output format.
