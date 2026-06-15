# Exercise 02: Simple Loan Calculator

**Estimated time:** 12–15 minutes

---

## Goal

You will complete helper functions to:

* Safely parse numeric input
* Compute loan interest
* Compute total repayment
* Classify loan risk
* Format currency properly

You will fill in the function bodies in **`loan.py`**.
Do NOT change function names, parameters, or return types.

---

## Concepts Practiced

* `float()` conversion
* `try/except ValueError`
* Boolean logic and comparisons
* Mathematical operations (`*`, `+`)
* Conditional classification
* f-strings with formatting (`:.2f`)
* Importing and using a helper function from another local file

---

## Important Rule

The function `validate_positive` is provided in:

```text
finance_utils.py
```

You **must import and use**:

```python
from .finance_utils import validate_positive
```

inside `loan.py`.

The tests will monkeypatch `validate_positive` to verify that:

* You imported it
* You are actually calling it
* You are not replacing it with your own comparison

If you do not use `validate_positive`, some tests will fail.

---

## Required Behaviors

---

### `parse_float(text: str) -> float | None`

Attempt to convert `text` to a float.

#### If conversion fails:

* Print exactly:

  ```text
  BAD TEXT
  ```
* Return `None`

#### If conversion succeeds:

* If value is **not strictly greater than 0** (use `validate_positive`)

  * Print exactly:

    ```text
    Must be greater than 0
    ```
  * Return `None`
* Otherwise return the float

You must use:

```python
validate_positive(value)
```

for the positivity check.

---

### `calculate_interest(principal, rate, years)`

Return:

```python
principal * rate * years
```

---

### `calculate_total(principal, interest)`

Return:

```python
principal + interest
```

---

### `classify_risk(rate)`

Return:

* `"low risk"` if `rate < 0.03`
* `"moderate risk"` if `0.03 <= rate < 0.07`
* `"high risk"` if `rate >= 0.07`

Spelling and spacing must match exactly.

---

### `format_money(amount)`

Return a string formatted like:

```text
$123.45
```

Use an f-string and `:.2f`.

Examples:

* `0` → `$0.00`
* `12.3` → `$12.30`
* `12.345` → `$12.35`
* `-5.5` → `$-5.50`

---

## Example Flow

```
Enter principal amount: 1000
Enter annual rate (e.g., 0.05): 0.05
Enter number of years: 2

Interest: $100.00
Total repayment: $1100.00
Risk category: moderate risk
```

---

## What NOT To Do

* Do not change function names
* Do not modify `finance_utils.py`
* Do not remove the import
* Do not print extra text
* Do not change exact output messages
* Do not bypass `validate_positive`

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

* Printed output must match exactly:

  * `BAD TEXT`
  * `Must be greater than 0`
* The autograder imports your functions directly.
* Tests verify you are using `validate_positive` via monkeypatching.
