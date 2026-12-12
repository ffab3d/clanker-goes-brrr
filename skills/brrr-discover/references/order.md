# Make the next operation do the sorting

A bindery orders pages so a fold puts them in reading order. Which grouping survives the next physical or software operation? Keep the order useful for editing. Choose the delivery order for the person who receives it.

Three teams each need three pieces. A cutter hands off one whole sheet at a time, or one pile per position through the stack. Count team groups that must be handled across the three handoffs. Check piece identity as well as quantity.

    >>> sheets = [[(team, part) for part in range(3)] for team in "ABC"]
    >>> piles = list(zip(*sheets))
    >>> def effort(groups):
    ...     return sum(len({team for team, part in group}) for group in groups)
    >>> [(effort(layout), effort(zip(*layout))) for layout in (sheets, piles)]
    [(3, 9), (9, 3)]
    >>> def inventory(layout):
    ...     return sorted(piece for group in layout for piece in group)
    >>> inventory(sheets) == inventory(piles)
    True

**Reverse the choice.** A sheet-fed cutter reverses the winner for a stack cutter. If one file must serve both, try blocks that bound the worse handoff. If order is part of the promised data, use a separate delivery view.

**Project test.** Run the actual handoff. Rotate a sheet or swap equal-sized packets. Time the entire job and check each recipient's members against their expected set. The model measures fragmentation. Timing and human errors require a trial at the bench.
