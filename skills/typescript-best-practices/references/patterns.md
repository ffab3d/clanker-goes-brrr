# TypeScript patterns

Examples for the techniques in [SKILL.md](../SKILL.md). Choose the relevant section for the type problem at hand and adapt it to the repository's contracts, conventions, and supported TypeScript version.

## Branded types

A brand can prevent accidental swaps between otherwise identical primitive types. Use it when that distinction matters to callers and the construction path can establish the intended invariant.

```ts
type AgentId = string & { readonly __brand: "AgentId" };

function isAgentId(input: string): input is AgentId {
  return isUUID(input);
}

function parseAgentId(input: string): AgentId {
  if (!isAgentId(input)) throw new Error(`Invalid agent id: ${input}`);
  return input;
}

function focusAgent(id: AgentId): void {
  /* input is trusted */
}
```

Follow the repository's existing brand convention. This example establishes a UUID-shaped identifier; it does not establish that the agent exists or that the caller may access it.

## Discriminated unions

When states are mutually exclusive and require different data, a literal discriminant can make those relationships explicit. Independent optional fields do not need to become variants.

```ts
// This shape permits contradictory lifecycle states.
type LooseDiffState = { loading: boolean; diff?: GitDiff; error?: string };

// This union expresses the intended exclusive lifecycle states.
type DiffState =
  | { kind: "loading" }
  | { kind: "ready"; diff: GitDiff }
  | { kind: "error"; error: string };
```

Use the existing discriminant convention (`kind`, `type`, `tag`, or another name).

## Constructive modeling

Represent a useful invariant in the type when the operation's contract requires it. Incoming data may still need a runtime check before it satisfies that contract.

Non-empty, via a variadic tuple:

```ts
type NonEmpty<T> = [T, ...T[]];

// An optional result accommodates legitimate empty input.
function firstEntryOrUndefined(entries: string[]): string | undefined {
  return entries[0];
}

// This contract requires the caller to supply a nonempty collection.
function firstEntry(entries: NonEmpty<string>): string {
  return entries[0];
}
```

Where a plain `T[]` arrives, a guard can establish that fact:

```ts
const isNonEmpty = <T>(arr: T[]): arr is NonEmpty<T> => arr.length > 0;
```

Mutation through this reference or an alias can later empty the array. Preserve the invariant through ownership, copying, or appropriate checks where that risk exists; a type annotation does not freeze the value.

When the domain groups items into pairs:

```ts
type Pairs<T> = [T, T][];
```

A time range may use endpoints or a start plus duration, depending on its consumers. A duration field still needs validation when negative or nonfinite values are invalid:

```ts
type TimeRange = { start: Date; durationMs: number };

function createTimeRange(start: Date, durationMs: number): TimeRange {
  if (!Number.isFinite(durationMs) || durationMs < 0) {
    throw new RangeError("duration must be finite and nonnegative");
  }
  return { start, durationMs };
}
```

The constructor checks duration at creation; the public `number` field still allows unchecked construction or later mutation. Use a validated duration type or encapsulation if the invariant must survive those operations. Date validity and range overflow are separate constraints to handle if the contract requires them.

## Simplest total type

An ordinary array is sufficient when empty input has a defined result:

```ts
const sum = (xs: number[]) => xs.reduce((a, b) => a + b, 0); // [] is 0, fine
```

An assertion or unexpected empty value is a reason to inspect the contract. If callers must provide a nonempty collection, the stronger input type can express that requirement:

```ts
// This signature does not establish the asserted nonempty invariant.
function newestSessionUnchecked(sessions: Session[]): Session {
  return sessions.at(0)!;
}

// This signature communicates the requirement to callers.
function newestSession(sessions: NonEmpty<Session>): Session {
  return sessions[0];
}
```

Returning `Session | undefined` is appropriate when empty input is legitimate. Preserve the existing contract unless changing it is part of the task.

## `unknown` over `any`

Use `unknown` for unvalidated values so consumers must establish what they need. Check the guarantees of an existing typed client or parser before adding another validation layer.

```ts
// Unrestricted access hides the assumption about the incoming shape.
function handleUnchecked(input: any) {
  return input.foo.bar;
}

// Narrowing exposes the facts established so far.
function handle(input: unknown) {
  if (typeof input === "object" && input !== null && "foo" in input) {
    // input.foo is present; its value still needs narrowing.
  }
}
```

Raw RPC payloads, `JSON.parse`, messages, file contents, and other external values may need validation. A TypeScript annotation alone does not establish their runtime shape.

## Reusing schemas

When the repository already has a schema for the same contract, reuse its validation and inferred type to avoid drift. A focused guard can be enough for a small invariant; choose the mechanism appropriate to the existing code.

```ts
import { z } from "zod";

const UserSchema = z.object({
  id: z.string().uuid(),
  role: z.enum(["admin", "member"]),
});

type User = z.infer<typeof UserSchema>;

function parseUser(input: unknown): User {
  return UserSchema.parse(input);
}
```

Use `safeParse` when the caller handles failure as a result, or the equivalent API in the repository's schema library. This example does not require adding a schema dependency.

## Narrowing and assertions

A type assertion supplies a compile-time claim without checking runtime data. Prefer validation or inference when it can establish the needed fact. A localized assertion may be justified by an invariant TypeScript cannot infer or by a library typing limitation; preserve the evidence behind that claim. `as const` is a separate tool for literal inference.

```ts
import { z } from "zod";

// This assertion does not validate the input.
const user = data as User;

// This predicate fails to establish every required User field.
function isUser(data: unknown): data is User {
  return typeof data === "object" && data !== null && "id" in data;
}

// For unvalidated input, this schema establishes the User shape.
const userSchema = z.object({ id: z.string(), name: z.string() });
type User = z.infer<typeof userSchema>;

function parseUser(data: unknown): User {
  return userSchema.parse(data);
}
```

When a type already owns the contract, a compatible schema annotation can expose drift between the schema's output type and the interface. In this example, removing `name` makes the schema incompatible with `User`.

```ts
type User = { id: string; name: string };

const userSchema: z.ZodType<User> = z.object({ id: z.string(), name: z.string() });
```

When an assertion is involved in the problem being fixed, identify why TypeScript cannot infer the fact:

- Mutually exclusive states: a discriminant may express their relationship.
- Overly wide source type: narrow the facts the consumer needs.
- Unvalidated input: use the appropriate parser or guard at that boundary.
- A valid invariant beyond inference: keep a focused assertion supported by that invariant. A brand or `satisfies` cannot create runtime evidence by itself.

## Choosing a narrowing operation

Choose the operation that fits the value and the contract:

- **Discriminant check:** distinguish known union variants.
- **`in`:** establish property presence; validate its value separately when needed.
- **`typeof` / `instanceof`:** establish primitive or class facts, accounting for the value's source.
- **User-defined guard:** express a reusable predicate that checks the type it promises.

```ts
function area(s: Shape): number {
  if ("radius" in s) return Math.PI * s.radius ** 2; // narrowed to circle
  return s.width * s.height; // narrowed to rect
}
```

This example assumes `Shape` is a closed union of a circle with a required `radius` and a rectangle with required `width` and `height`.

## Type guards

A predicate must establish the claim its return type makes. Checking a discriminant may be sufficient for an already validated union:

```ts
function isCircle(s: Shape): s is Shape & { kind: "circle" } {
  return s.kind === "circle";
}
```

The same check would not validate an arbitrary external object's other fields. Use direct narrowing when a separate predicate adds no useful meaning or reuse.

## Exhaustiveness

For a closed union where every new variant requires handling, assigning the remaining value to `never` can expose omissions at compile time. Use the repository's existing exhaustiveness pattern if it has one.

```ts
// Value-returning switch
function area(s: Shape): number {
  switch (s.kind) {
    case "circle":
      return Math.PI * s.radius ** 2;
    case "rect":
      return s.width * s.height;
    default: {
      const _exhaustive: never = s;
      return _exhaustive;
    }
  }
}

// Void switch
function handle(s: Shape): void {
  switch (s.kind) {
    case "circle":
      drawCircle(s);
      break;
    case "rect":
      drawRect(s);
      break;
    default: {
      const _exhaustive: never = s;
      void _exhaustive;
    }
  }
}
```

These are alternatives for value-returning and statement switches. They assume the input is a valid member of the union; unknown external variants still need handling according to the boundary contract.

## `satisfies`

`satisfies` checks assignability while retaining useful information about the expression. Contextual typing can still affect inference; it is not runtime validation or a universal substitute for an assertion.

```ts
// The assertion exposes the broader Config type.
const assertedConfig = { theme: "dark", cols: 3 } as Config;

// This checks compatibility and retains the inferred expression shape.
const config = { theme: "dark", cols: 3 } satisfies Config;
```

The inferred type of `theme` depends on the declaration of `Config`, including whether it uses a literal union or a plain string.

## Boundary validation

Establish the needed guarantee where data enters or changes trust level. Reuse an existing guarantee only while intervening operations preserve it.

- **Wire formats:** preserve the protocol's unknown-field policy. Ignoring unknown fields can support forward compatibility; rejecting them may be part of the contract. Do not change parser behavior by default.
- **Persisted JSON:** handle parse failures and version differences according to the storage contract and recovery behavior.
- **Internal checks:** keep guards that establish a different invariant, contain a failure, or protect against mutation and concurrency. Remove duplicate checks only after confirming equivalent guarantees.

## Schema-derived types

When a generated type and the consumer represent the same contract, deriving a subset can avoid drift. A separate interface remains appropriate when it defines an intentional domain boundary or stable public API.

```ts
// A duplicated shape needs maintenance if it is meant to track the schema.
type CheckSummary = {
  totalCount: number;
  checks: { name: string; status: string }[];
};
function renderChecks(s: CheckSummary) {
  /* ... */
}

// A derived subset tracks the shared schema contract.
import type { ChecksMessage } from "<generated module>";
function renderChecksFromSchema(s: Pick<ChecksMessage, "totalCount" | "checks">) {
  /* ... */
}
```

Utility types such as `Pick`, `Omit`, `Parameters`, `ReturnType`, `Awaited`, and `typeof` are useful when that coupling is intended.

## Object args

Named options can clarify ambiguous signatures. Preserve an established API unless changing it is part of the task; both forms below can be suitable.

```ts
// An established positional argument with named options.
openFile(uri, {
  startLineNumber: 10,
  startColumn: 1,
  endLineNumber: 10,
  endColumn: 1,
});

// An alternative when a single named input better serves the API.
openFile({
  uri,
  selection: {
    startLineNumber: 10,
    startColumn: 1,
    endLineNumber: 10,
    endColumn: 1,
  },
});
```

Consider allocation costs when measurements or the application's constraints make them relevant. Argument style alone does not justify a performance refactor.

## Runtime integration checks

Types describe the contract but do not establish framework timing, cleanup, or external effects. For a change that depends on those properties, exercise the real primitive at the relevant boundary:

- A disposal change should demonstrate that the resource or subscription is released, using the framework's existing cleanup or leak checks where available.
- A scheduling change should run the affected callback, queue, or lifecycle, with controlled inputs and observable results. A mocked scheduler cannot establish the scheduler's actual ordering.
- A UI change whose correctness depends on focus, layout, or interaction should be tried in the running build at the affected path.

Use test doubles to control unavailable services or error scenarios when useful, while keeping the behavior being proved real. Reuse the repository's test harness and choose checks for the changed contract; these examples do not require broad new infrastructure for a local type edit.

## Structured diagnostics

When adding diagnostics for an operational failure, use the existing logging interface and include the fields that connect the symptom to its cause: a request or job ID, the relevant state or operation, and an error category. Keep those fields useful for filtering and correlation rather than hiding all context in an interpolated sentence.

An intentional command-line result is part of the program's output contract. Preserve it separately from diagnostics, and follow the repository's handling of private values and error details. This is a technique for a concrete observability need, not a requirement to add a logging dependency or replace every console call.
