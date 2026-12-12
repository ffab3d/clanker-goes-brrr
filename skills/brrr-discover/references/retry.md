# Recover a result when the reply is lost

A till reprints an existing receipt. A second purchase of the same items earns a new one. Give the intention an identity before delivery, and let its owner answer what happened. Losing the acknowledgment must leave a way to resolve uncertainty.

    >>> issued = {}
    >>> def submit(desk, attempt, item):
    ...     key = (desk, attempt)
    ...     if key in issued and issued[key][0] != item:
    ...         return "conflict"
    ...     return issued.setdefault(key, (item, len(issued) + 1))[1]
    >>> _ = submit("A", 7, "tea")  # reply lost
    >>> submit("A", 7, "tea"), submit("A", 8, "tea"), submit("A", 7, "coffee")
    (1, 2, 'conflict')
    >>> submit("B", 7, "tea"), len(issued)
    (3, 3)

**Reverse the choice.** Equal payloads do not imply one intention. A read of an unavailable or stale ledger cannot prove absence. Without durable deduplication at the effect boundary, replaying a write may repeat it.

**Project test.** Drop the reply after a commit, then drop the recovery read. Try Enter again, restart and retry from another client. Recover the original result or show it as unresolved. Also simulate a request that never arrived and give it a safe recovery path. This in-memory exercise assumes sequential calls. Check atomicity, expiry and scope with the actual owner. See [idempotence](../../principle-make-operations-idempotent/SKILL.md).
