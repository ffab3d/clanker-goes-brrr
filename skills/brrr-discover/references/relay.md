# Stop making a person carry data between callers

At a service desk, a second entrance need not create a second ledger. Watch a person move a result from one application to another. Identify the operation, output and authority each caller actually needs. Try an existing export first. A shell pipeline might need a stable CLI. A conversational client might need an MCP tool for that same operation. Use only surfaces with demonstrated callers.

Two displays share a label. Give the second caller less access. A copy of the human view loses both distinctions.

    >>> roster = [("a7", "Echo", "east"), ("c2", "Echo", "west")]
    >>> def ready(allowed):
    ...     return [(key, name) for key, name, desk in roster if desk in allowed]
    >>> ready({"east", "west"}), ready({"west"}), ready(set())
    ([('a7', 'Echo'), ('c2', 'Echo')], [('c2', 'Echo')], [])
    >>> dict((name, key) for key, name in ready({"east", "west"}))
    {'Echo': 'c2'}

**Reverse the choice.** If the person is adjudicating an exception, preserve that decision. If the recipient already accepts the native export, remove the copying instructions before building a service.

**Project test.** Use two actual clients, supply scope from the trusted host and check errors, output order, stable identity and denial. Keep human display formatting separate. This function only models projection. It exercises no transport or authentication.
