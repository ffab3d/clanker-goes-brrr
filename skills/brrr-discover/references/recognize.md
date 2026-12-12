# Make a spoken reference carry the right relationship

An engineer asks for “take two” of a recording. The sound engineer knows which session it belongs to. Give the user a reference they can say and recognize without a naming chore. Keep the durable ID for lookup. Discover which part should persist by playing these events aloud.

    >>> def label(family, take):
    ...     return f"{family} {take:02d}"
    >>> takes = {"job-83": ("mint hill", 1), "job-87": ("mint hill", 2),
    ...          "job-92": ("red dune", 1)}
    >>> [label(*takes[j]) for j in ("job-83", "job-87", "job-83", "job-92")]
    ['mint hill 01', 'mint hill 02', 'mint hill 01', 'red dune 01']
    >>> remote = {"job-17": ("mint hill", 1)}
    >>> len({label(*x) for x in (takes | remote).values()}), len(takes | remote)
    (3, 4)

**Reverse the choice.** Two independent desks can issue the same label. Disambiguate at the point of use or keep the existing identifier if people only ever paste it. A label alone cannot authorize an action.

**Project test.** Derive a display reference from existing creation events. Try a lost reply, deliberate repeat, unrelated work, old printed link and two desks joining. Test with actual listeners and the real width budget. This model checks relationships. Recall, pronunciation and allocation need separate tests.
