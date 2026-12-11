---
name: principle-boundary-discipline
description: "Apply when wiring validation, error handling, or framework adapters. Parse domain values at boundaries, keep the framework shell thin, and establish which invariants internal code can rely on."
---

# Boundary Discipline

Validate and narrow data where it enters through CLI arguments, config, environment variables, network calls, persisted records, or external APIs. The boundary adapter owns parsing, transport details, and translation of domain failures into the caller's error format. Business rules should normally consume domain values rather than framework request objects.

Keep the shell thin: receive input, establish the needed guarantees, call the domain operation, and perform or report its effects. A pure function is useful for a rule that can be expressed entirely through its inputs and result; it separates the decision from I/O and framework lifecycle. Extract that rule when it clarifies the changed behavior, rather than wrapping a trivial expression in another layer. Preserve transport types when they are an intentional public contract.

Two review questions locate the work:

- **Where is this invariant established?** Trace every relevant entry point before removing repeated validation or nil checks. Trust a guarantee while intervening operations preserve it. Keep checks for distinct invariants, failure containment, or mutation and concurrency; a static type alone is not runtime proof.
- **Can the shell call this rule as a pure function?** For example, a CLI can parse flags into validated options, pass those options to a function that computes a plan, then execute the plan through filesystem adapters. The planning rule need not know which CLI framework invoked it.
