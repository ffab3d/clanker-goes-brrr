# Change the representation without forcing every reader to move

A bilingual catalog can point both names at one item. Ask who controls the switch. Try accepting old and new representations at one boundary and keeping one internal meaning. Look for an intention the old representation cannot express before promising a round trip.

    >>> def decode(value):
    ...     return {"ink": value} if isinstance(value, str) else value
    >>> def legacy(value):
    ...     return value["ink"] if set(value) == {"ink"} else None
    >>> decode("blue") == decode({"ink": "blue"})
    True
    >>> legacy(decode("blue")), legacy({"ink": "blue", "follow": "ocean"})
    ('blue', None)

**Reverse the choice.** A linked color cannot always be reduced to today's shade. Reject loss or provide an explicit snapshot where appropriate. If all readers are owned and migrate together, a second representation may only create future work.

**Project test.** Read an old fixture, update it, reopen with the oldest supported reader, roll back and make the next edit. Verify semantics and unknown fields. State which combinations are required. The model assumes validated inputs and uses absence to flag an unsupported conversion. See [migration](../../principle-migrate-callers-then-delete-legacy-apis/SKILL.md).
