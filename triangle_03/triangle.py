from __future__ import annotations

from .geom_utils import validate_min  # noqa: F401


def parse_side(text: str) -> float | None:
    """
    Convert `text` to a float side length.

    On ValueError:
      - print `BAD TEXT`
      - return None

    If the number is NOT greater than 0:
      - print `Must be greater than 0`
      - return None

    You MUST use validate_min(value, 0) for the > 0 check.
    """
    ...


def is_triangle(a: float, b: float, c: float) -> bool:
    """
    Return True if a, b, c form a valid triangle.

    Rules:
    - a, b, c must all be > 0
    - triangle inequality must hold:
        a + b > c
        a + c > b
        b + c > a
    """
    ...


def classify_triangle(a: float, b: float, c: float) -> str:
    """
    Return one of:
    - "equilateral"
    - "isosceles"
    - "scalene"
    - "not a triangle"
    """
    ...


def main() -> None:
    print("Triangle Type Checker")

    a = parse_side(input("Enter side a: "))
    if a is None:
        return

    b = parse_side(input("Enter side b: "))
    if b is None:
        return

    c = parse_side(input("Enter side c: "))
    if c is None:
        return

    t = classify_triangle(a, b, c)
    print(f"Triangle type: {t}")


if __name__ == "__main__":
    main()
