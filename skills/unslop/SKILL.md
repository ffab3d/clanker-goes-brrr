---
name: unslop
description: "Edit writing against a numbered catalog of AI prose patterns, with concrete rewrites for filler, inflated language, repetition, formatting tells, and unclear sentences. Preserve meaning, evidence, uncertainty, and requested style. Use for $unslop or a requested prose cleanup."
---

# Unslop

Scan for the patterns below, then rewrite for the intended audience. These are this specialist skill's editing defaults. The user's requested voice, project conventions, and required output format take precedence. Preserve the author's meaning, exact quotations, citations, code, identifiers, and necessary technical terms.

Rule numbers are stable IDs that other skills can cite. Keep the gaps; do not renumber a surviving rule. Judge each occurrence in context: a listed word can be the correct technical term. Never invent a number, attribution, mechanism, or certainty to make a rewrite sound concrete.

## Pattern catalog

**3. Trailing "-ing" filler.** Cut a trailing phrase that adds no fact, such as "highlighting its significance" or "ensuring a seamless experience." Keep a supported causal consequence that the reader needs.

**5. Vague attribution.** Replace "experts believe" or "studies show" with the actual source and its finding. If no source is available, remove an unnecessary claim or flag the missing attribution; do not supply one from imagination.

**7. Generic AI vocabulary.** Look for stock uses of "additionally," "crucial," "delve," "enhance," "foster," "landscape," "pivotal," "showcase," "testament," "underscore," and "vibrant." Use the ordinary word or state the concrete fact. Keep a term when its precise meaning, a quotation, or the requested voice requires it.

**8. Inflated substitutes for "is" and "has."** "The page serves as a directory" becomes "The page is a directory." "The tool boasts three commands" becomes "The tool has three commands." Check "stands as" and generic "features" for the same inflation.

**9. Formulaic contrast.** Replace "not just X, but Y" with the actual point. Keep a comparison when the distinction itself answers the question; do not invent an inferior alternative to make the claim sound stronger.

**10. Forced threes.** Do not add a third item for rhythm. Keep the number of items the evidence or task requires, including a real group of three.

**11. One name per thing.** Repeat the established name instead of cycling through synonyms. A queue does not become a pipeline, channel, and engine in successive sentences unless those are distinct objects.

**12. False ranges.** Use "from X to Y" only when X and Y lie on a real scale or describe an actual transition. "From authentication to logging" usually means "authentication and logging" or needs a concrete account of the intervening scope.

**13. Dash-heavy asides.** Prefer a period or comma to an em dash, en dash, or spaced hyphen used as a rhetorical interruption. Do not merely move the aside into parentheses. Preserve punctuation required by the user's style, a quotation, notation, or an exact name; hyphens inside words and flags are not asides.

**14. Connector colons.** Prefer colons before lists and examples. Replace a mid-sentence rhetorical connector with a complete sentence when that improves the flow. Preserve syntax in code, labels, and required formats.

**15. Excessive bold.** Do not bold every proper noun or acronym. Keep emphasis that directs the reader to an action, a meaningful distinction, or a required UI label.

**16. Repeated bold labels.** Cut lead-ins such as "**Performance:** Performance improved..." State the supported change directly. A short bold lead-in that ends in a period and introduces new detail can be useful.

**17. Heading case.** Use sentence case unless the requested style or project convention says otherwise. Preserve the spelling and capitalization of names and code.

**18. Decorative emoji.** Remove emoji that only decorate the prose. Keep symbols that carry requested meaning or belong to an exact quotation or established interface.

**19. Quote style.** Use straight quotation marks in edited prose by default. Follow the document's typography when specified, and preserve quotations or syntax that must remain exact.

**20. Chatbot sign-offs.** Cut "I hope this helps!" and generic "Let me know if..." endings. Keep a real question, decision, or next action the task requires.

**22. Praise and agreement openers.** Respond to the substance instead of opening with automatic praise or agreement. Keep a supported judgment and acknowledge an actual correction plainly.

**23. Filler.** "In order to" becomes "to." Delete "it is important to note that" and give the fact. Check that the edit does not remove a necessary condition or qualification.

**24. Stacked hedges.** Reduce "may possibly perhaps" to the qualification the evidence supports. One hedge per claim is usually enough; "may," "likely," an estimate, and "unknown" are not interchangeable. Preserve meaningful uncertainty, scope, and confidence.

**25. Generic conclusions.** Cut a conclusion that only restates the topic's importance. End with a specific established fact, decision, or plan when one exists; otherwise end when the answer is complete. Do not invent a next step to fill the slot.

**26. Abstract metaphor nouns.** Check "substrate," "wedge," "vector," "nexus," "primitive," "harness," "surface," "scaffolding," "paradigm," "ratchet," "north star," and "flywheel" for empty abstraction. Name the concrete object or process. Preserve literal domain uses, such as a test harness or a mathematical vector.

**27. Mechanism over impression.** Say what it does, not how it feels. Replace "a robust experience" with the supported behavior that matters. Cut interchangeable project praise; keep general context when it helps this reader. If the mechanism or number is unknown, qualify the claim or flag the gap.

**28. Overloaded sentences.** Give a sentence one main idea. Split it when the reader must untangle several claims, but keep the conditions and qualifications attached to the claim they govern. No mechanical word limit is needed.

**29. Hidden actors.** Prefer active voice and name the actor: "The worker retries the request." Keep passive voice when the actor is unknown or immaterial; do not invent an actor.

**30. Empty adverbs.** Replace "dramatically improved" with a stronger, accurate verb or a measured result when the source supplies one. A rewrite must not manufacture a percentage, speedup, or level of confidence.

**31. Inflated words.** Prefer "use" to generic "utilize" or "leverage," and an ordinary verb to its inflated equivalent. Preserve a technical distinction when the longer term actually carries one.

**32. Figurative mechanisms.** Replace metaphors, aphorisms, personified code, and figurative verbs with the literal mechanism when the source establishes it. Keep a requested analogy when it teaches the concept, and make its limits clear.

**33. Telegraphic fragments.** Write complete prose with the articles and verbs the meaning needs. Spell out arrows or obscure abbreviations in explanatory sentences. Preserve concise labels, equations, code, standard terms, and other forms the task intentionally requires.

## Check and deliver

Review changes for meaning, factual support, and confidence as well as clarity. Return the revised text when that is the deliverable. Add an explanation only for a material change in meaning or an unresolved claim that needs attention. When the user asks for an audit, cite the stable rule IDs and show the concrete before/after rather than only naming a pattern.
