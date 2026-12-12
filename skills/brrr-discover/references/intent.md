# Preserve the edit that changes no pixels

A tailor pins one costume at today's length. Tomorrow a new standard applies to everything unpinned. Ask which things that look the same today should move together on the next edit. Make that future difference visible in preview.

    >>> def width(shared, override):
    ...     return shared if override is None else override
    >>> instances = [None, 8, 0]
    >>> [width(8, x) for x in instances]
    [8, 8, 0]
    >>> [width(12, x) for x in instances]
    [12, 8, 0]
    >>> compacted = [None if x == 8 else x for x in instances]
    >>> [width(12, x) for x in compacted]
    [12, 12, 0]

**Reverse the choice.** If the user wants a snapshot with no future inheritance, a resolved value may be exactly right. Preserve a link only when a future change needs it. Zero, an empty string and absence can represent three different intentions.

**Project test.** Save a matching override, reopen, change the parent and undo. Compare the ordinary instance, pinned instance and deliberate empty value. Carry that distinction through copy, reset and export where promised. Try the same question on issued itineraries and draft templates.
