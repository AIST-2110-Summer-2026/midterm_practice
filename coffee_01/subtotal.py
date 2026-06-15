from __future__ import annotations


def get_subtotal(prices: list[float]) -> float:
    """
    Return the sum of all prices.
    Assume the list may be empty (then subtotal is 0.0).
    """
    subtotal = 0.0
    for price in prices:
        subtotal += price
    return subtotal
