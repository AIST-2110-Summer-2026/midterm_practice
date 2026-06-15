# Exercise 01: Coffee Shop Splitter

**Estimated time:** 12–15 minutes

---

## Goal

You will complete helper functions that compute a simple receipt:

* Parse numeric input safely
* Validate prices and rates
* Calculate subtotal, tax, tip, and total
* Optionally split the total
* Format money to two decimal places

You will fill in the function bodies in **`coffee.py`**.
Do **not** change function names, parameters, or return types.

---

## Concepts Practiced

* `float()` and `int()` conversions
* `try/except ValueError`
* Boolean logic and comparisons (`>=`, `<=`, etc.)
* Mathematical operations (`+`, `*`, `/`)
* f-strings with formatting (`:.2f`)
* Importing and using a function from another local file

---

## Important Rule

The subtotal logic is provided in `subtotal.py`.

You **must use**:

```python
from .subtotal import get_subtotal
```

and call `get_subtotal(prices)` inside `calc_subtotal`.

The tests verify that you are using the imported function.

Do NOT rewrite the subtotal logic yourself.

---

## Required Behaviors

### Parsing Functions

#### `parse_float(text: str) -> float | None`

* If conversion succeeds → return the float
* If conversion fails →

  * print exactly:

    ```text
    BAD INPUT
    ```
  * return `None`

---

#### `parse_int(text: str) -> int | None`

* If conversion succeeds → return the int
* If conversion fails →

  * print exactly:

    ```text
    BAD INPUT
    ```
  * return `None`

---

### Validation Functions

#### `is_valid_rate(rate: float) -> bool`

Return `True` only if:

```python
0 <= rate <= 1
```

Otherwise return `False`.

---

#### `is_valid_price(price: float) -> bool`

Return `True` only if:

```python
price >= 0
```

Otherwise return `False`.

---

### Subtotal (Import Required)

#### `calc_subtotal(prices: list[float]) -> float`

You must return:

```python
get_subtotal(prices)
```

Do NOT reimplement the loop yourself.

---

### Math Calculations

* `calc_tax(subtotal, tax_rate)` → `subtotal * tax_rate`
* `calc_tip(subtotal, tip_rate)` → `subtotal * tip_rate`
* `calc_total(subtotal, tax, tip)` → `subtotal + tax + tip`

---

### Splitting the Bill

#### `split_total(total: float, people: int) -> float | None`

* If `people == 0`:

  * print exactly:

    ```text
    NO PEOPLE
    ```
  * return `None`

* Otherwise:

  * return `total / people`

Do **not** raise `ZeroDivisionError`.
Handle it properly.

---

### Formatting Money

#### `format_money(amount: float) -> str`

Return a string formatted like:

```text
$12.30
```

Use an f-string and `:.2f`.

---

## Example Flow

```text
How many items? 2
Enter price for item 1: 10
Enter price for item 2: 5
Enter tax rate (e.g., 0.07): 0.1
Enter tip rate (e.g., 0.20): 0.2

Subtotal: $15.00
Tax:      $1.50
Tip:      $3.00
Total:    $19.50
```

---

## What NOT To Do

* Do not change function names
* Do not change return types
* Do not modify `subtotal.py`
* Do not remove the import
* Do not print extra text
* Do not use input inside helper functions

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

* The autograder imports your functions directly.
* Output must match exactly (including capitalization and spacing).
* Printed messages must match exactly:

  * `BAD INPUT`
  * `NO PEOPLE`
