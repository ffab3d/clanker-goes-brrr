---
name: teach
description: "Explain a body of work, how it behaves, and the reasons behind it at the reader's requested depth. Use for $teach, 'teach me this', 'help me really understand X', or 'explain this change or subsystem to me'."
---

# Teach

Explain what a thing is, how it works, and why it is built that way at the person's pace. The goal is understanding; an explanation request does not by itself authorize implementation changes. The user's requested depth, style, and format take precedence over the defaults below.

## Find the account worth teaching

1. Choose the few things the reader should understand from why they are asking: about to change the code, reviewing it, debugging it, or learning the area. Infer their existing knowledge from the conversation; skip what they plainly know instead of making them complete a questionnaire.
2. Read enough source to orient yourself. Use [how](../how/SKILL.md) to investigate behavior and [why](../why/SKILL.md) to investigate the record behind the design. A broad subsystem often needs both; a narrow question may need one. Run independent investigations in parallel when supported and useful, inheriting the session model. Reuse existing findings rather than repeating their work.
3. Blend the results into one account. Preserve the confidence language from `why`: a hedge can be a finding about missing evidence, not filler. Distinguish observed behavior, documented intent, and inferred reasons. Correct a mistaken premise with its evidence.

## Build understanding

Start with a plain definition using the thing's common name. Tie it to the case in front of the reader: "In this list, we use virtualization to..." Then explain the problem it solves, the mechanism, the deeper reasons, and the edge cases relevant to the question. A list of functions and constants is useful reference material, but does not by itself explain how they work together.

Walk through a concrete event when it makes the mechanism click: the person opens a long chat, scrolls up, triggers a request, or changes a setting. Connect each visible action to the relevant state or data transition. Choose the example from the actual implementation; do not invent behavior to complete the story.

Give the smallest complete account first, then develop the depth already requested. Keep a conversation at the requested pace. When the user wants an interactive explanation, pause at a natural boundary and follow their lead. Do not force quizzes, ask them to repeat the explanation, announce "Pause," or withhold a requested full explanation behind another turn.

## Show the mechanism

Open the relevant diff, code, trace, or available debugger output when it teaches faster than an abstract description. Use a diagram for relationships, a concrete example for behavior, and observed screenshots for spatial or UI claims.

Build a complicated picture in stages when that helps the reader. For example, show A to B, then add C, then a return path; retain the earlier labels so each view extends the same account. A compact complete diagram may suffice when the reader can follow it at once. The number of parts does not impose a mandatory figure count.

Use the visual tools the session actually exposes. A labeled schematic can illustrate layout or overlap; distinguish it from a captured screen. Never present an invented image as evidence of the application's state. A simple point may need no figure.

## Voice and reply

Write as to a colleague: concrete mechanisms, normal sentence case, stable names, and enough detail to make the idea click. Avoid stock teaching labels such as "the key insight," "at its core," or "here is the tricky part" when the explanation can state the fact directly. Apply [unslop](../unslop/SKILL.md) when a prose cleanup is useful while preserving the evidence's qualifications.

For example, when supported by the implementation: "Virtualization runs in two parts, one for rendering and one for loading from disk. When an item scrolls out past the buffer, both its DOM node and its in-memory data are evicted." This is an example of a concrete explanation, not a claim that every virtualized list behaves that way.

Include internal investigation or coordination details only when they help the reader understand the subject. Do not substitute a report about your research for the explanation itself.

**Reply:** what the thing is, how it works, and why, with source evidence and remaining uncertainty where relevant. Name a useful `how` or `why` thread only when it offers a meaningful next direction.
