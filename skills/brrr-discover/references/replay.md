# Keep the minimum evidence that can distinguish two histories

A stage manager records the order of cues. Two performances can end with the same set lit while only one flashed before the curtain opened. Identify the distinction a support engineer needs before collecting more data.

    >>> def play(events):
    ...     open_curtain = lamp = flash = False
    ...     for event in events:
    ...         if event == "open":
    ...             open_curtain = True
    ...         if event == "on":
    ...             lamp = True
    ...             flash |= not open_curtain
    ...     return (open_curtain, lamp), flash
    >>> play(["open", "on"]), play(["on", "open"])
    (((True, True), False), ((True, True), True))
    >>> play(["open", "wait", "on"]) == play(["open", "on"])
    True

**Reverse the choice.** A timing failure may require intervals or an external result. An incomplete trace cannot reconstruct a missing fact. If recording would expose sensitive content, prefer a synthetic reproduction. Keep any capture bounded, consented and scoped.

**Project test.** Replay a failing and a harmless sequence without live effects. Delete events until removing one destroys the distinction. Confirm the reduced case still fails on the original code and passes after repair. If a normal regression fixture suffices, stop there. See [trace forensics](../../brrr-mode/playbooks/trace-forensics.md).
