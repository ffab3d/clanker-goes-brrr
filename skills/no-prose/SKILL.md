---
name: no-prose
description: "Reduce agent-facing prose to the rules that change behavior, and replace mechanical rules with existing checks when practical. Use for $no-prose or instruction cleanup."
---

# No prose

Audit the files or directories the user named, otherwise the repository's agent-facing instructions. Preserve operational knowledge while reducing what a fresh Codex session must load.

## Inventory

Read applicable `AGENTS.md`/`AGENTS.override.md` files, relevant `.agents/skills/` files, and linked operational docs. Distinguish broad model steering from actual repository conventions, permission boundaries, requested outputs, and explicit opt-in workflows. Identify stale claims, duplication, mechanical rules, and judgment calls. For a broad audit, record file sizes; a small cleanup does not need a generated inventory.

## Simplify

1. Remove broad formatting, coding, or frontend prescriptions one at a time when they add no task-specific value. Preserve genuine project conventions, design constraints, output contracts, and deliberate user-invoked behavior. Remove stale or duplicate claims after checking the implementation and callers; keep a pointer when the authoritative check still needs to be discoverable.
2. Prefer an existing type, lint, or repository gate for a recurring mechanical rule. Add a check only when its protection justifies the maintenance cost; verify that it catches a real violation. Do not invent tests that mirror a reversible wording edit.
3. Keep operational, permission, and security constraints until their real enforcement is established. Lack of a benchmark does not justify deleting a safety or ownership rule.
4. Keep root instructions concise. Move task-specific detail to an on-demand skill or scoped instruction file without losing a discovery path. Do not move all context into `AGENTS.md` to make loading automatic.
5. Stop when the scoped text is accurate, concise, and discoverable. Do not turn a simple audit into an unrequested multi-run evaluation.

## Evaluate uncertain instructions

When the user requests evidence of effectiveness or a consequential instruction remains uncertain, use the brrr-mode [Eval playbook](../brrr-mode/playbooks/eval.md). Define representative tasks, an objective rubric, a budget, and a prune rule before running. Change one tuning dimension at a time. Compare the same tasks at the actual production model and reasoning setting, holding tools, available context, and other relevant conditions fixed unless that condition is the variable under study. Record the settings actually used. Use isolated inputs and fresh reviewers where supported.

Grade artifacts without identifying the condition. Check tool traces for leakage only when those traces are actually available. Report missing instrumentation and avoid claims about which instructions were read if that cannot be observed. Apply conclusions only within the tested scope; preserve required constraints.

## Deliver

Report the useful deletions, authoritative checks, surviving judgment rules, and validation actually performed. A proposed evaluation is not a measured improvement. Complete the authorized edits and stop optional checking once the remaining risk is resolved.
