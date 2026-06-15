# Exercise 04: BMI Calculator + Category

**Estimated time:** 10–12 minutes

---

## Goal

You will complete helper functions to:

* Safely parse numeric input within a range
* Compute BMI using weight and height
* Classify BMI into health categories
* Format BMI correctly

You will fill in the function bodies in **`bmi.py`**.
Do NOT change function names, parameters, or return types.

---

## Concepts Practiced

* `float()` conversion
* `try/except ValueError`
* Boolean comparisons and compound conditions
* Mathematical operations (division and exponentiation)
* Conditional classification
* f-strings with formatting (`:.1f`)
* Importing and using a helper function from another file

---

## Important Rule

The function `validate_range` is provided in:

```
health_utils.py
```

You **must import and use**:

```python
from .health_utils import validate_range
```

inside `bmi.py`.

Specifically, in `parse_positive_in_range`, you must call:

```python
validate_range(value, low, high)
```

The tests will monkeypatch `validate_range` to verify that:

* You imported it correctly
* You are actually calling it
* You are not replacing it with your own comparison

If you do not use `validate_range`, some tests will fail.

---

## Required Behaviors

---

### 1️⃣ `parse_positive_in_range(text, low, high) -> float | None`

Attempt to convert `text` to a float.

#### If conversion fails:

* Print exactly:

  ```
  BAD TEXT
  ```
* Return `None`

#### If conversion succeeds:

* If the value is **not within the allowed range** (must satisfy `validate_range(value, low, high)`):

  * Print exactly:

    ```
    OUT OF RANGE
    ```
  * Return `None`

* Otherwise return the float

---

## Valid Ranges

* Weight must be in **(0, 500]**
* Height must be in **(0, 3]**

That means:

* Greater than `low`
* Less than or equal to `high`

---

### 2️⃣ `compute_bmi(weight_kg, height_m) -> float`

Use the formula:

```
BMI = weight_kg / (height_m ** 2)
```

Return the computed float.

---

### 3️⃣ `classify_bmi(bmi) -> str`

Return one of the following **exact strings**:

* `"underweight"` if `bmi < 18.5`
* `"normal"` if `18.5 <= bmi < 25.0`
* `"overweight"` if `25.0 <= bmi < 30.0`
* `"obese"` if `bmi >= 30.0`

Spelling and spacing must match exactly.

---

### 4️⃣ `format_bmi(bmi) -> str`

Return the BMI formatted to **one decimal place**, with no units.

Examples:

* `22.84` → `"22.8"`
* `22.85` → `"22.9"`
* `0.0` → `"0.0"`

Use an f-string and `:.1f`.

---

## Example Flow

```
Enter weight (kg): 70
Enter height (m): 1.75

BMI: 22.9
Category: normal
```

---

## What NOT To Do

* Do not change function names
* Do not modify `health_utils.py`
* Do not remove the import
* Do not print extra text
* Do not change exact output messages
* Do not bypass `validate_range`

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
* `OUT OF RANGE`

The autograder imports your functions directly.

Tests verify you are using `validate_range` via monkeypatching.
