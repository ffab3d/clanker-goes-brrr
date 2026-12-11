# Prompt validation: 2026-12-11

This records a small behavioral smoke check of the [three-model guidance](../skills/brrr-mode/references/model-tuning.md). It is evidence for this exercise, not a production benchmark or a claim that the prompt is optimal for every workload.

## Setup

Fresh isolated workers were configured through the available agent tool as `gpt-6.3-astra`, `gpt-6-luna`, and `gpt-6.1-terra`. Each received the same task and fixture contents, the current `brrr-mode` and `technical-writing` paths, and its own writable task directory. No model-specific reasoning override was supplied. The runner controlled the inherited/default reasoning setting; the user's production effort was not provided or matched. Tools and the local environment were shared, while task files were separate.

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

The initial Luna run showed that a valid saved artifact did not ensure compliance with the chat response contract. The Luna adjustment now explicitly asks the model to check the final reply itself against the requested format, independently of any saved file.

A fresh Luna worker reran the same task in a clean fixture after that single instruction change and returned the required JSON directly. The initial failure is retained above. One failed run followed by one successful run is a useful regression signal; it does not establish a failure rate or prove that the added sentence caused the improvement.

## Other checks and remaining coverage

Repository validation checks skill metadata, relative resource links, explicit-invocation policy files, and the diff. The two changed executable TypeScript example blocks were exercised through Node's TypeScript stripping for collection behavior and finite/nonnegative duration validation; this is not a TypeScript typecheck. Runtime watcher code is unchanged by this adaptation.

This exercise did not test screenshots or live UI navigation, animation continuity, a prolonged multi-unit run, a genuine permission blocker, or feedback that changes mid-task. It did not measure token cost, latency, success rates, or production performance. The [model-tuning cases](../skills/brrr-mode/references/model-tuning.md#compare-changes-where-they-will-run) define those follow-up comparisons when a concrete decision warrants them. The full Bun/Commander suite and TypeScript typecheck remain unrun in this environment.
