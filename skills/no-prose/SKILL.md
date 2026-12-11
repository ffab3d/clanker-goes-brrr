---
name: no-prose
description: "Audit agent-facing prose claim by claim, replace mechanical rules with real enforcement, and evaluate uncertain guidance with blinded ablation when warranted. Preserve specialist knowledge, required contracts, and discoverability. Use for $no-prose or instruction cleanup."
---

# No prose

Audit the files or directories the user named, otherwise the repository's agent-facing instructions. Preserve operational knowledge while reducing what a fresh Codex session must load.

## Inventory

Read applicable `AGENTS.md`/`AGENTS.override.md` files, relevant `.agents/skills/` or repository skill sources, and architecture, specification, or operational docs within the scope. Distinguish always-loaded instructions from material loaded only for a specific task. Record per-file and total byte sizes before and after a multi-file audit; a small cleanup does not need a generated inventory.

Classify each claim, not only each file: restates an authoritative implementation or check; mechanically enforceable; operational or permission constraint; or domain knowledge and judgment that the task needs. Identify stale statements and duplicate sources. A detailed catalog, example, or decision framework in an explicitly invoked skill is not redundant merely because a model might know it.

## Simplify

1. Remove broad formatting, coding, or frontend prescriptions one at a time when they add no task-specific value. Preserve genuine project conventions, design constraints, output contracts, and deliberate user-invoked behavior. Check the implementation and callers before deleting a stale or duplicate claim; keep a pointer when the authoritative source still needs to be discoverable.
2. Follow [encode-lessons-in-structure](../principle-encode-lessons-in-structure/SKILL.md) for a recurring mechanical rule. Reuse an existing type, typed API, lint, or gate. Add enforcement only within scope and when its protection justifies its maintenance cost; an actionable diagnostic names the supported replacement. Prove the check catches a real violation and permits a valid case before removing the instruction it replaces. Preserve rationale or discovery information that the check cannot express.
3. Keep operational, permission, and security constraints until their real enforcement is established. Lack of a benchmark does not justify deleting a safety or ownership rule.
4. Keep root instructions concise. Move task-specific detail to an on-demand skill or scoped instruction file without losing a discovery path. Do not move all context into `AGENTS.md` to make loading automatic.
5. Stop when the scoped text is accurate, concise, and discoverable. Do not turn a simple audit into an unrequested multi-run evaluation.

## Evaluate uncertain instructions

When the user requests evidence of effectiveness or a consequential instruction remains uncertain, use the brrr-mode [Eval playbook](../brrr-mode/playbooks/eval.md). If only concise required guardrails survive, or the task was a straightforward audit, finish without inventing an ablation exercise. Otherwise retain this experimental framework:

1. Pick one or two representative real repository tasks, with an objective rubric and automated probes for the behavior at risk. Include the specialist task when testing a specialist skill; a one-line answer does not measure a tutorial-writing standard.
2. Set the budget and prune rule before running. For example, on a defined scoring scale, retain the larger text set only if its median improves by at least two points with no probe regressions. State what difference would change the decision and what remains a required constraint regardless of score.
3. Use isolated inputs differing only in the guidance under test. Useful arms are **A: full current task guidance**, **B: domain-specific guidance**, and **C: minimal root guidance with optional skill material omitted**. All arms retain the same user requirements, application schemas, permissions, and actual task inputs. Test one coherent change at a time when a three-arm comparison would mix unrelated effects.
4. For a stochastic comparison, plan three fresh isolated replicates per condition when the budget permits. Use fewer only with the resulting uncertainty stated; add runs when variability could change the decision. Hold tasks, tools, relevant context, model, and production reasoning settings fixed, and record the settings actually exposed. Do not claim independence for reused context.
5. Audit available task-local records for input reads and leakage from sibling variants, history, or earlier runs. Distinguish files actually read from instructions supplied in context. Missing trace access is a limitation, not proof that a skill was unused.
6. Grade outputs and built artifacts without revealing condition labels, model names, branch identities, or agent commentary that gives the treatment away. Run objective probes first. Use a fresh judge when judgment is needed and supported, inheriting the configured model; counterbalance close pairwise comparisons by reversing order. Keep the task context needed to judge the result.

Apply the predeclared rule only within the experiment's scope. Report insufficient power, leakage, or unrepresentative tasks before making a deletion claim. Do not delete a skill simply because another task never opened it. A useful failed trial can justify fixing a type, test, or lint; it does not automatically justify adding another prose rule.

## Deliver

Report the useful deletions, authoritative checks, preserved specialist or judgment rules, and validation actually performed. For an ablation, include each arm's median, spread, probe pass rate, instruction sizes, observed reads, and leakage or instrumentation gaps. Explain where text helped or hurt and apply the declared decision without hiding failed runs. A proposed evaluation is not a measured improvement. Complete the authorized edits and stop optional checking once the remaining risk is resolved.
