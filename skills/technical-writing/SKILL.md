---
name: technical-writing
description: "Layered technical-writing standard: Diátaxis structure, Google developer style, STE instruction clarity, and Global English syntax. Use for $technical-writing or when writing or reviewing docs, RFCs, readmes, PR descriptions, or commit messages."
---

# Technical writing

Write so the intended reader understands on the first read. Identify what they need to understand or do and the required format, using the conversation and existing material when possible. The user's requested style, depth, and output contract and the project's conventions take precedence over these defaults. Apply the layers relevant to the writing task.

## Choose the document's purpose (Diátaxis)

- **Tutorial: learn by doing.** Say what the learner will build and what they need to start. Give a reliable path with visible results at useful milestones; say what the learner should see. Keep explanations focused on the step and link to deeper background.
- **How-to: reach a goal.** Name the guide by the task, assume the reader's relevant competence, and state prerequisites. Give actions in execution order, the common case first, and branches where conditions change the route. Show how to recognize success.
- **Reference: look up facts.** Mirror the structure of the API, command, configuration, or other subject. Give precise names, inputs, outputs, defaults, constraints, and errors where relevant. Keep it complete for its stated scope and distinguish documented behavior from speculation.
- **Explanation: understand why.** Bound the topic and explain the design decisions, history, assumptions, constraints, alternatives, and tradeoffs that matter. Label judgment and opinion so the reader can distinguish them from established behavior.

Choose a dominant purpose. Combine supporting material when it helps the reader complete the task; split and link documents when that improves discovery or maintenance. Do not force a document into separate files merely to satisfy the categories.

## Write to the reader (Google developer style)

- Lead with the information the reader needs most. Use familiar, concrete words and the real symbol, file, flag, or command name. Define unfamiliar terms or named patterns on first use; call the same thing by the same name throughout.
- Prefer clear actors and active verbs. Use "you" for the reader and present tense for current behavior. Use passive voice when the actor is unknown or does not matter to the explanation.
- Write procedures as direct commands. Put a condition before its action and show the common case before exceptions. Avoid calling the procedure "easy" or telling the reader to "simply" do it; state the action and prerequisites.
- Be specific: explain that a column rename breaks a query, rather than saying a schema change "can cause issues." Keep examples and qualifications that help the reader understand the consequence.
- Give headings meaningful, descriptive text, normally in sentence case. Keep a coherent heading hierarchy; use one page title and avoid skipped levels unless the project's format requires otherwise.
- Use numbered lists for ordered steps and bullets for parallel items. Introduce the list's purpose and keep items grammatically parallel. Choose tables, diagrams, or prose when they communicate the relationship more clearly.
- Use descriptive link text that identifies the destination. Format code, paths, flags, and symbols as code; identify UI controls by their exact visible labels, normally in **bold**. Follow the project's documentation conventions when they differ.

## Make procedures clear (STE instruction rules)

- Give separately executable actions their own instructions. Keep each action's necessary condition and result with it; split a dense sentence when several actions or outcomes compete for attention. Sentence length is a signal to inspect, not a word limit.
- Put a warning or prerequisite before the step it guards. State the affected operation and consequence clearly enough for the reader to choose the right action.
- Use one term for each concept and a consistent verb for the same action. Make the object of each instruction explicit when omission could change what the reader does.
- Keep articles, prepositions, and structural words such as "that" when they clarify the relationship. Do not shorten a procedure into telegraphic fragments that leave the actor, object, or condition unclear.

## Remove ambiguity (Global English)

- Put modifiers such as "only" and "not" next to the words they modify. Check that their position expresses the intended restriction.
- Make every "it," "they," "this," and "which" have an obvious referent. Repeat the noun when a pronoun could refer to several objects or an entire preceding clause.
- Break up long noun strings with verbs or prepositions. Keep the technical term intact when it is the name readers need to recognize.
- Make the scope of "and" and "or" explicit. Repeat an article or other shared word when doing so prevents a misread; use separate clauses or a list when the grouping remains unclear.
- Prefer literal language when an idiom, abbreviation, or metaphor would require cultural knowledge or obscure a technical meaning. Preserve established terminology and the user's intended voice.

## Preserve meaning and audience

Keep facts traceable to supplied sources, implementation, or observed results. Distinguish current behavior, proposals, measurements, and expectations. Preserve meaningful uncertainty, scope, and qualifications when simplifying a sentence; do not turn an estimate or untested claim into a fact.

Treat internal discussion, instructions, and coordination notes as drafting context. Include them in the deliverable only when relevant and appropriate for its intended readers. Product UI strings follow the product's copy guidelines; documentation rules do not replace them.

Cut repetition and words that do no work, while keeping the reasoning and examples the reader needs. Vary sentence length naturally. If a style rule makes a sentence less clear, revise another way. Use the [unslop](../unslop/SKILL.md) skill when that specific prose pass is requested or useful, without requiring it for every document.

## Check the result

Verify concrete names, paths, links, commands, examples, and factual claims against the relevant source and revision. Check prerequisites and expected results for procedures. Make counts and directory-tree claims true for the version being delivered; include the command that regenerates a generated inventory when the reader needs to maintain it.

Format code snippets according to their language and repository conventions. Check that examples match the described API and label illustrative or unexecuted examples honestly. Use an existing documentation check when the change affects something it validates; a wording edit does not need unrelated runtime tests.

For PR descriptions, explain the problem, the change, resulting behavior, and the evidence or limitations that help a reviewer decide. Include tables or other detail when they serve that purpose. Keep commit messages compatible with the repository's convention.

Deliver the requested text or edited files. Mention unresolved factual questions or material changes to meaning; do not make the reader reconstruct the result from a report about the writing process.
