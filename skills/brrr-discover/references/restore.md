# Let the owner undo one change

A cook can read, copy and revert a recipe without running a kitchen. Test the smallest thing the owner needs to move, diff and restore. A portable document may be sufficient for one writer. Before designing tables, try restoring yesterday's settings on a second machine.

    >>> import json
    >>> saved = json.dumps({"version": 1, "ink": "blue", "size": 6})
    >>> a, b = json.loads(saved), json.loads(saved)
    >>> a["ink"] = "red"
    >>> b["size"] = 9
    >>> json.loads(saved)["ink"], json.loads(json.dumps(a))["ink"]
    ('blue', 'red')
    >>> writes = [json.dumps(a), json.dumps(b)]
    >>> json.loads(writes[-1])
    {'version': 1, 'ink': 'blue', 'size': 9}

**Reverse the choice.** The second save lost a valid edit. Atomic file replacement alone does not solve concurrent updates. Try separate ownership, revision checks or transactions. A database may earn its place through querying, independent writers or invariants across records. A portable export can coexist with it.

**Project test.** Inspect the diff, interrupt a real save, open a corrupt or future version without destroying the last good state, and replay overlapping changes. Spend complexity where these fail. The model covers serialization and stale writers only.
