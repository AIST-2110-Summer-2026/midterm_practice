# Exercise 03: Triangle Type Checker

**Estimated time:** 12–15 minutes

---

## Goal

You will complete helper functions to:

* Safely parse triangle side lengths
* Determine whether three sides form a valid triangle
* Classify the triangle type

You will fill in the function bodies in **`triangle.py`**.
Do NOT change function names, parameters, or return types.

---

## Concepts Practiced

* `float()` conversion
* `try/except ValueError`
* Boolean logic and comparisons
* Mathematical comparisons
* Compound conditions (`and`)
* Importing and using a helper function from another file

---

## Important Rule

The function `validate_min` is provided in:

```
geom_utils.py
```

You **must import and use**:

```python
from .geom_utils import validate_min
```

inside `triangle.py`.

Specifically, in `parse_side`, you must use:

```python
validate_min(value, 0)
```

to check that the side is greater than 0.

The tests will monkeypatch `validate_min` to verify that:

* You imported it correctly
* You are actually calling it
* You are not replacing it with your own comparison

If you do not use `validate_min`, some tests will fail.

---

## Required Behaviors

---

### `parse_side(text: str) -> float | None`

Attempt to convert `text` to a float.

#### If conversion fails:

* Print exactly:

  ```
  BAD TEXT
  ```
* Return `None`

#### If conversion succeeds:

* If the value is **not strictly greater than 0** (using `validate_min(value, 0)`):

  * Print exactly:

    ```
    Must be greater than 0
    ```
  * Return `None`

* Otherwise return the float

---

### `is_triangle(a, b, c) -> bool`

Return `True` only if:

* All sides are greater than 0
* The triangle inequality holds:

```
a + b > c
a + c > b
b + c > a
```

If any of these conditions fail, return `False`.

---

### `classify_triangle(a, b, c) -> str`

Return one of the following **exact strings**:

* `"equilateral"`: all three sides equal
* `"isosceles"`: exactly two sides equal
* `"scalene"`: all sides different
* `"not a triangle"`: if `is_triangle` returns `False`

Classification must follow this logic:

1. If it is not a valid triangle → `"not a triangle"`
2. If all sides equal → `"equilateral"`
3. If exactly two sides equal → `"isosceles"`
4. Otherwise → `"scalene"`

Spelling and spacing must match exactly.

---

## Example

Input:

```
3
3
3
```

Output:

```
Triangle type: equilateral
```

---

## What NOT To Do

* Do not change function names
* Do not modify `geom_utils.py`
* Do not remove the import
* Do not print extra text
* Do not change exact output messages
* Do not bypass `validate_min`

Only `main()` should handle user interaction.

---

## Running Tests

From the repo root:

```bash
python -m pytest -q
```

Or use the Codespaces test runner.

---

## Grading Notes

Printed output must match exactly:

* `BAD TEXT`
* `Must be greater than 0`

The autograder imports your functions directly.

Tests verify you are using `validate_min` via monkeypatching.
