# Make invalid increments impossible to issue

A dial can stop at exact positions. Find the smallest unit the author can actually choose. If you own the control, store a count of valid steps, and format it only at the edge. For data someone else owns, check the contract before changing accepted precision or spelling.

    >>> from fractions import Fraction
    >>> def ticks(text, step):
    ...     value = Fraction(text) / step
    ...     return value.numerator if value.denominator == 1 else None
    >>> [ticks(s, Fraction(1, 10)) for s in ("0.1", "0.10", "0.1001", "1e-1")]
    [1, 1, None, 1]
    >>> ticks("0.001", Fraction(1, 1000))
    1

**Reverse the choice.** A supplier may promise thousandths, arbitrary precision or preservation of the original text. One internal grid could silently change that meaning. Validate the input grammar and limits before converting. This arithmetic model accepts more spellings than many public formats.

**Project test.** Check two equivalent spellings, a value between steps, both range limits and a round trip through an older client. Try generating the invalid value from the actual control. Preserve the existing rounding rule if one was promised. See [modeling the domain](../../principle-model-the-domain/SKILL.md).
