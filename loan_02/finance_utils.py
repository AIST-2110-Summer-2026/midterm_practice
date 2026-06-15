from __future__ import annotations


def validate_positive(value: float) -> bool:
    """
    Return True if value is strictly greater than 0.
    """
    return value > 0