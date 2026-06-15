from __future__ import annotations

from .health_utils import validate_range  # noqa: F401


def parse_positive_in_range(text: str, low: float, high: float) -> float | None:
    """
    Convert `text` to float.

    On ValueError:
      - print `BAD TEXT`
      - return None

    If the value is not within the allowed range:
      - print `OUT OF RANGE`
      - return None

    You MUST use validate_range(value, low, high) to check the range.
    """
    ...


def compute_bmi(weight_kg: float, height_m: float) -> float:
    """
    BMI = weight_kg / (height_m)²
    """
    ...


def classify_bmi(bmi: float) -> str:
    """
    - bmi < 18.5: "underweight"
    - 18.5 ≤ bmi < 25.0: "normal"
    - 25.0 ≤ bmi < 30.0: "overweight"
    - bmi ≥ 30.0: "obese"
    """
    ...


def format_bmi(bmi: float) -> str:
    """
    Format BMI to 1 decimal place, like "22.4"
    (no units).
    """
    ...

def main() -> None:
    print("BMI Calculator")

    w = parse_positive_in_range(input("Enter weight (kg): "), 0, 500)
    if w is None:
        return

    h = parse_positive_in_range(input("Enter height (m): "), 0, 3)
    if h is None:
        return

    bmi = compute_bmi(w, h)
    category = classify_bmi(bmi)

    print(f"BMI: {format_bmi(bmi)}")
    print(f"Category: {category}")


if __name__ == "__main__":
    main()
