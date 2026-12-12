# Put the check where the mistake becomes possible

A printer signs off a particular proof. A reprint should consume the issued proof by identity. If the software accepts any draft plus a separate approved flag, a perfectly correct preview can still print the wrong thing. Try making the invalid transition unavailable.

    >>> issued = {"ticket-7": b"doors at six"}
    >>> draft = b"doors at eight"
    >>> def print_issue(ticket):
    ...     return issued[ticket] if ticket in issued else None
    >>> print_issue("ticket-7"), print_issue("draft-8")
    (b'doors at six', None)
    >>> approved = True
    >>> (draft if approved else None) == print_issue("ticket-7")
    False

**Reverse the choice.** A live display might be required to follow edits. An approval can expire or be revoked. Confirm the right to act at the time of use and preserve the decision with its owner.

**Project test.** Change the draft between preview and execution, open two windows and substitute an unknown or revoked reference. Try the real keyboard shortcut and a direct program call. Verify the resulting bytes and side effects. This model assumes immutable issued content and omits authorization. See [encoding lessons in structure](../../principle-encode-lessons-in-structure/SKILL.md).
