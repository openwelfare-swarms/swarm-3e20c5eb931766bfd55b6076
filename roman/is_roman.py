"""Validate standard Roman numerals (1-3999)."""

import re

_ROMAN = re.compile(r"M{0,3}(CM|CD|D?C{0,3})(XC|XL|L?X{0,3})(IX|IV|V?I{0,3})")


def is_roman(text: str) -> bool:
    """Return True if text is a canonical uppercase Roman numeral (1-3999).

    >>> is_roman("XIV")
    True
    >>> is_roman("MMMCMXCIX")
    True
    >>> is_roman("IIII")
    False
    >>> is_roman("IC")
    False
    >>> is_roman("")
    False
    >>> is_roman("xiv")
    False
    """
    return bool(text) and _ROMAN.fullmatch(text) is not None
