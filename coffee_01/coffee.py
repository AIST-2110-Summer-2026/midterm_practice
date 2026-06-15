from __future__ import annotations

from .subtotal import get_subtotal  # noqa: F401

def parse_float(text: str) -> float | None:
    """
    Try to convert `text` to a float.
    Return the float on success;
    Print `BAD INPUT` & return None on failure (ValueError).
    """
    ...


def parse_int(text: str) -> int | None:
    """
    Try to convert `text` to an int.
    Return the int on success; 
    Print `BAD INPUT` & return None on failure (ValueError).
    """
    ...


def is_valid_rate(rate: float) -> bool:
    """
    A rate is valid if it is between 0 and 1 inclusive.
    Example: 0.07 for 7% tax, 0.20 for 20% tip.
    """
    ...


def is_valid_price(price: float) -> bool:
    """
    A price is valid if it is ≥ 0.
    """
    ...


def calc_subtotal(prices: list[float]) -> float:
    """
    Return the sum of all prices.
    Assume the list may be empty (then subtotal is 0.0).
    You must use the `get_subtotal` method from `subtotal.py`
    """
    ...


def calc_tax(subtotal: float, tax_rate: float) -> float:
    """
    Return subtotal x tax_rate.
    tax_rate is expected to be a valid rate (0..1).
    """
    ...


def calc_tip(subtotal: float, tip_rate: float) -> float:
    """
    Return subtotal x tip_rate.
    tip_rate is expected to be a valid rate (0..1).
    """
    ...


def calc_total(subtotal: float, tax: float, tip: float) -> float:
    """
    Return subtotal + tax + tip.
    """
    ...


def split_total(total: float, people: int) -> float | None:
    """
    Return total ÷ people.

    If there's a zero division error, print `NO PEOPLE` & return None.
    """
    ...
    
def format_money(amount: float) -> str:
    """
    Format a money amount with exactly two decimals, like `$12.30`.

    Hint: use an f-string with :.2f
    """
    ...


def main() -> None:
    """
    Interactive program (not graded heavily, but useful to run).
    Keep helper functions pure; do input/printing here.
    """
    print("Coffee Shop Splitter")

    raw_count = input("How many items? ")
    count = parse_int(raw_count)
    if count is None or count < 0:
        print("Invalid item count.")
        return

    prices: list[float] = []
    for i in range(count):
        raw_price = input(f"Enter price for item {i + 1}: ")
        price = parse_float(raw_price)
        if price is None or not is_valid_price(price):
            print("Invalid price.")
            return
        prices.append(price)

    raw_tax = input("Enter tax rate (e.g., 0.07): ")
    tax_rate = parse_float(raw_tax)
    if tax_rate is None or not is_valid_rate(tax_rate):
        print("Invalid tax rate.")
        return

    raw_tip = input("Enter tip rate (e.g., 0.20): ")
    tip_rate = parse_float(raw_tip)
    if tip_rate is None or not is_valid_rate(tip_rate):
        print("Invalid tip rate.")
        return

    subtotal = calc_subtotal(prices)
    tax = calc_tax(subtotal, tax_rate)
    tip = calc_tip(subtotal, tip_rate)
    total = calc_total(subtotal, tax, tip)

    print()
    print(f"Subtotal: {format_money(subtotal)}")
    print(f"Tax:      {format_money(tax)}")
    print(f"Tip:      {format_money(tip)}")
    print(f"Total:    {format_money(total)}")

    raw_people = input("Split between how many people (enter 1 for no split)? ")
    people = parse_int(raw_people)
    if people is None or people < 0:
        print("Invalid people count.")
        return

    per_person = split_total(total, people)
    if per_person is None:
        print("Cannot split between 0 people.")
        return

    if people <= 1:
        print("No split applied.")
    else:
        print(f"Per person: {format_money(per_person)}")


if __name__ == "__main__":
    main()
