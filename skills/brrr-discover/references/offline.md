# Let work continue while a decision waits

A field notebook records observations before reconnection. A booking desk can commit only one person to the last place. Separate what someone may author independently from what requires an exclusive decision. Try local drafts first. If multiple people edit the same document, test a mergeable representation against their actual intentions.

    >>> east = {("east", 1): "finch"}
    >>> west = {("west", 1): "finch"}
    >>> east | west == west | east == (east | west) | east
    True
    >>> len(east | west), len(set((east | west).values()))
    (2, 1)
    >>> grants = {("east", 1): "seat 8"} | {("west", 1): "seat 8"}
    >>> len(grants) == len(set(grants.values()))
    False

**Reverse the choice.** Two records might be independent sightings or two counts of the same bird. Confirm the unit. The union assumes stable unique event IDs with immutable values. Editable text, deletions and conflicting updates need explicit semantics. A merge alone cannot allocate a scarce seat.

**Project test.** Disconnect two clients, edit, restart, reconnect in both orders, then lose the acknowledgment of acceptance. Check intent, visible pending state, duplicate delivery and ownership. If nobody edits concurrently, test a simple outbox before adding a collaboration engine. See [separating writers](../../principle-separate-before-serializing-shared-state/SKILL.md).
