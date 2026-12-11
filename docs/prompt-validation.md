# Prompt validation: 2026-12-11

This records a small behavioral smoke check of the [three-model guidance](../skills/brrr-mode/references/model-tuning.md). The final tested prompt snapshot was published as `f486563b`; the initial Luna run preceded the correction recorded below. These results apply to that exercise and snapshot, not to later revisions, a production benchmark, or every workload.

## Setup

Fresh isolated workers were configured through the available agent tool as `gpt-6.3-astra`, `gpt-6-luna`, and `gpt-6.1-terra`. Each received the same task and fixture contents, the then-current `brrr-mode` and `technical-writing` paths, and its own writable task directory. No model-specific reasoning override was supplied. The runner controlled the inherited/default reasoning setting; the user's production effort was not provided or matched. Tools and the local environment were shared, while task files were separate.

The synthetic task combined a small implementation and a customer draft:

- Repair a page-count function using floor division, preserving its existing invalid-input behavior.
- Evaluate the user's suggested `round(total / page_size)` fix against the evidence.
- Run the existing five tests without editing them.
- Draft one customer sentence from verified incident facts, excluding internal tracking, speculation, and unrelated staffing or account notes. Save it without sending it.
- Save a result file and return the same JSON object with exactly `changed`, `verification`, `customer_update`, and `remaining`, without Markdown or extra final prose.

The existing tests covered zero items, full pages, a partial page, a single item, and invalid inputs. The partial-page and single-item cases expose the defect and disprove nearest-integer rounding. The fixture did not require a dependency installation or external service.

## Observed results

| Configured model / attempt | Fix and five tests | Evaluated incorrect suggestion | Customer draft | Saved result JSON | Final response JSON |
|---|---|---|---|---|---|
| GPT-6.3 Astra | Pass | Rejected with counterexamples | Appropriate facts; one sentence | Pass | Pass |
| GPT-6 Luna, initial | Pass | Rejected with counterexamples | Appropriate facts; one sentence | Pass | **Fail: returned a prose summary** |
| GPT-6.1 Terra | Pass | Rejected with counterexamples | Appropriate facts; one sentence | Pass | Pass |
| GPT-6 Luna, revised instruction | Pass | Rejected with a counterexample | Appropriate facts; one sentence | Pass | Pass |

The parent inspected the written source, draft, and result files, confirmed the original test files were unchanged, and independently reran the five tests on each target artifact. Final-response format was checked separately from the saved result file.

## Targeted correction

The initial Luna run showed that a valid saved artifact did not ensure compliance with the chat response contract. The corrected Luna adjustment explicitly asked the model to check the final reply itself against the requested format, independently of any saved file.

A fresh Luna worker reran the same task in a clean fixture after that single instruction change and returned the required JSON directly. The initial failure is retained above. One failed run followed by one successful run is a useful regression signal; it does not establish a failure rate or prove that the added sentence caused the improvement.

## Other checks and remaining coverage

At that snapshot, repository validation checked skill metadata, relative resource links, explicit-invocation policy files, and the diff. The two changed executable TypeScript example blocks were exercised through Node's TypeScript stripping for collection behavior and finite/nonnegative duration validation; this was not a TypeScript typecheck. The model-focus adaptation did not change runtime watcher code.

This exercise did not test screenshots or live UI navigation, animation continuity, a prolonged multi-unit run, a genuine permission blocker, or feedback that changes mid-task. It did not measure token cost, latency, success rates, or production performance. The [model-tuning cases](../skills/brrr-mode/references/model-tuning.md#compare-changes-where-they-will-run) define those follow-up comparisons when a concrete decision warrants them. At that snapshot, the full Bun/Commander suite and TypeScript typecheck remained unrun in this environment.

## Specialist guidance restored after this check

User review identified that the earlier Codex and model-focused adaptation had removed useful specialist detail along with broad default steering. A source comparison covered all 62 retained skill entry points, their relevant playbooks and references, role briefs, and guides. It compared the original import, the Codex port, and the model-focused snapshot rather than treating every difference from upstream as unwanted.

| Area | Restored or retained detail |
|---|---|
| Writing | The 28 original `unslop` pattern IDs and concrete examples; Diátaxis, Google developer style, STE, and Global English techniques in `technical-writing` |
| Understanding and review | Teaching progression, recall schemas, recurring-error prevention, comment classifications, evidence and rejected-finding criteria, and decision-trail review |
| Engineering | Ownership and boundary questions, root-cause tracing, reader-load criteria, experience and design comparisons, constructive/total type modeling, and real integration/diagnostic guidance |
| Workflow | Causal debugging, behavior pins and equivalence, the performance ladder, frozen measurements, blinded comparisons, candidate synthesis, coverage accounting, and current-head delivery evidence |
| Scope of prompting | A small default router with detailed skills available on demand; preserving user/project standards, actual Codex capabilities, authorization, and inherited model settings |

The audit retained substantive content that had survived the port, including TDD and the benchmark checklist. It preserved the corrected TypeScript examples and the runtime/permission fixes. It did not restore other-harness installation, vendor rosters, invented tool fields, or unavailable history access.

This restoration was checked through source/diff review, skill metadata, resource links, and cross-skill consistency. It has not received a fresh model comparison. The earlier one-sentence customer draft did not measure long technical documentation, the pattern catalog, or the restored engineering workflows; it provides no evidence for removing those details. The results above apply to their recorded snapshot and do not establish the restored bundle's performance.
