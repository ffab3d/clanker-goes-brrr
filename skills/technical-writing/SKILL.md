---
name: technical-writing
description: "Write or revise technical material for its intended readers and purpose, preserving project conventions and requested output requirements. Use for $technical-writing, documentation revisions, RFCs, readmes, PR descriptions, or commit messages."
---

# Technical writing

Identify the intended audience, what they need to understand or do, and the required format. Use the conversation and existing material to infer these when possible. Follow the user's requested depth and the project's templates, terminology, code formatting, and product copy guidelines.

## Draft or revise

1. Lead with the information the reader needs most. Include enough context, reasoning, and examples to answer their question; remove repetition and details that do not help that audience.
2. Organize around the purpose. A tutorial may need steps and expected results, a how-to prerequisites and actions, a reference precise lookup information, and an explanation decisions and tradeoffs. Combine these when the reader's task benefits; split documents only when discovery or maintenance improves.
3. Keep facts traceable to the supplied sources, implementation, or observed results. Distinguish current behavior, proposals, measurements, and expectations. Preserve meaningful uncertainty and qualifications when simplifying a sentence.
4. Treat internal discussion, instructions, and coordination notes as drafting context. Include them in the deliverable only when relevant and appropriate for its intended readers.
5. Choose prose, lists, tables, diagrams, and examples for the information they carry. Preserve an explicit style or format request. Do not impose sentence caps, punctuation bans, or a second style pass by default.

## Check the result

Verify concrete names, paths, links, commands, examples, and claims against the relevant source. Format code snippets according to their language and repository conventions. Use an existing documentation check when the change affects something it validates; a wording edit does not need unrelated runtime tests.

For PR descriptions, explain the problem, the change, resulting behavior, and the evidence or limitations that help a reviewer decide. Include tables or other detail when they serve that purpose. Keep commit messages compatible with the repository's convention.

Deliver the requested text or edited files. Mention unresolved factual questions or material changes to meaning; do not make the reader reconstruct the result from a report about the writing process.
