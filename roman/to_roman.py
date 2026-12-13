"""Convert integers to Roman numerals."""

_PAIRS = (
    (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
    (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
    (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I"),
)


def to_roman(number: int) -> str:
    """Return the Roman numeral for an integer from 1 to 3999.

    >>> to_roman(1)
    'I'
    >>> to_roman(1994)
    'MCMXCIV'
    >>> to_roman(3999)
    'MMMCMXCIX'
    >>> to_roman(0)
    Traceback (most recent call last):
    ...
    ValueError: number must be an int from 1 to 3999
    """
    if type(number) is not int or not 1 <= number <= 3999:
        raise ValueError("number must be an int from 1 to 3999")
    parts = []
    for value, symbol in _PAIRS:
        count, number = divmod(number, value)
        parts.append(symbol * count)
    return "".join(parts)
