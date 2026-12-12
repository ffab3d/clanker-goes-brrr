# Finish a changing list without losing your place

A conductor takes roll before passengers disembark. If acting on a list changes its membership, decide what “all” means before choosing a pager. Try one mechanism that works whether processed entries disappear or remain.

    >>> def walk(shrink, freeze):
    ...     queue = list("abcdef")
    ...     source = queue[:] if freeze else queue
    ...     result = []
    ...     for offset in range(0, len(source), 2):
    ...         batch = source[offset:offset+2]
    ...         result.extend(batch)
    ...         if shrink:
    ...             for key in batch:
    ...                 queue.remove(key)
    ...     return "".join(result)
    >>> [(walk(s, False), walk(s, True)) for s in (False, True)]
    [('abcdef', 'abcdef'), ('abef', 'abcdef')]

**Reverse the choice.** A fixed set misses later arrivals. A live subscription has different semantics. For a huge or concurrently changing set, consider a consistent read or stable cursor with an explicit cutoff. A snapshot of membership does not freeze permissions.

**Project test.** Insert and remove an item between pages, deny one item, interrupt the batch and restart. Compare exact identities and repeated effects against the promised set. Include the price of gathering keys. If paging is already stable, keep it.
