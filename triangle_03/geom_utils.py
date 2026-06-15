from __future__ import annotations


def validate_min(value: float, min_value: float) -> bool:
    """
    Return True if value is strictly greater than min_value.
    """
    return value > min_value