# Delete a question when the answer cannot affect the decision

A team that has already lost a best-of-five match cannot win by playing two more games. For a preliminary choice, try every plausible answer to the next question. If the action is invariant, can you defer the question until it matters?

A workshop needs all three parts to fit a height limit of ten. One height is uncertain.

    >>> def fits(heights):
    ...     return all(h <= 10 for h in heights)
    >>> {fits([8, b, 15]) for b in range(9, 13)}
    {False}
    >>> {fits([8, b, 7]) for b in range(9, 13)}
    {False, True}

**Reverse the choice.** Once the blocker moves, measuring the uncertain part can change the plan. Untrusted bounds, a missing fact or independent obligations invalidate the shortcut. A skipped planning question confers no approval. Preserve all required checks.

**Project test.** Identify the very next action, give two credible conflicting answers and show whether the action changes. Check interior cases when endpoints are insufficient. Move the blocker and verify the question returns. Use a fixed arrangement and trusted ranges for this model.
