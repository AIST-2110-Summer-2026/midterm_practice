from __future__ import annotations

from .finance_utils import validate_positive


def parse_float(text: str) -> float | None:
    """
    Try to convert text to float.
    Return float on success;  
    Print `BAD TEXT` & return None on ValueError.
    Print `Must be greater than 0` when text is less than 0 & return None
        you must use `validate_positive` for this
    """
    ...


def calculate_interest(principal: float, rate: float, years: float) -> float:
    """
    interest = principal x rate x years
    """
    ...


def calculate_total(principal: float, interest: float) -> float:
    """
    total = principal + interest
    """
    ...


def classify_risk(rate: float) -> str:
    """
    - rate < 0.03 → `low risk`
    - 0.03 ≤ rate < 0.07 → `moderate risk`
    - rate ≥ 0.07 → `high risk`
    """
    ...


def format_money(amount: float) -> str:
    """
    Return string formatted to two decimals like `$123.45`
    """
    ...


def main() -> None:
    print("Simple Loan Calculator")

    raw_principal = input("Enter principal amount: ")
    principal = parse_float(raw_principal)

    if principal is None or not validate_positive(principal):
        print("Invalid principal.")
        return

    raw_rate = input("Enter annual rate (e.g., 0.05): ")
    rate = parse_float(raw_rate)

    if rate is None or not validate_positive(rate):
        print("Invalid rate.")
        return

    raw_years = input("Enter number of years: ")
    years = parse_float(raw_years)

    if years is None or not validate_positive(years):
        print("Invalid years.")
        return

    interest = calculate_interest(principal, rate, years)
    total = calculate_total(principal, interest)
    risk = classify_risk(rate)

    print()
    print(f"Interest: {format_money(interest)}")
    print(f"Total repayment: {format_money(total)}")
    print(f"Risk category: {risk}")


if __name__ == "__main__":
    main()
