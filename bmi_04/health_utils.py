from __future__ import annotations


def validate_range(value: float, low: float, high: float) -> bool:
    """
    Return True if value is > low and <= high.
    """
    return (value > low) and (value <= high)
