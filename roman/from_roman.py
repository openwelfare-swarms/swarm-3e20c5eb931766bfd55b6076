"""Convert Roman numerals to integers."""

_VALUES = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}


def from_roman(numeral: str) -> int:
    """Return the integer value of a Roman numeral (subtractive notation).

    >>> from_roman("XIV")
    14
    >>> from_roman("MCMXCIV")
    1994
    >>> from_roman("mmxxvi")
    2026
    >>> from_roman("")
    Traceback (most recent call last):
        ...
    ValueError: invalid Roman numeral: ''
    >>> from_roman("IIV")
    Traceback (most recent call last):
        ...
    ValueError: invalid Roman numeral: 'IIV'
    """
    s = numeral.upper() if isinstance(numeral, str) else ""
    if not s or any(c not in _VALUES for c in s):
        raise ValueError(f"invalid Roman numeral: {numeral!r}")
    total = 0
    for i, c in enumerate(s):
        v = _VALUES[c]
        total += -v if i + 1 < len(s) and v < _VALUES[s[i + 1]] else v
    # Reject non-canonical forms by round-tripping through the canonical encoder.
    if not 0 < total < 4000 or _canonical(total) != s:
        raise ValueError(f"invalid Roman numeral: {numeral!r}")
    return total


def _canonical(n: int) -> str:
    out = []
    for v, sym in ((1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"),
                   (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")):
        q, n = divmod(n, v)
        out.append(sym * q)
    return "".join(out)


if __name__ == "__main__":
    import doctest
    doctest.testmod()
