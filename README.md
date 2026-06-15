# AIST 2110 Exam Practice Repository

This repository contains structured practice exercises designed to help you prepare for the upcoming exam.

The exam will be function based and time constrained. These exercises are built to simulate that format. Each exercise focuses on writing and testing functions under realistic timing conditions.

You should treat each exercise as if it were an exam question. Set a timer and complete the required functions without external help. After finishing, run the tests to check your work.

---

## Purpose of This Repository

These exercises are designed to help you practice:

* Writing functions with parameters and return types
* Using explicit type conversion with `int()` and `float()`
* Handling invalid input using `try/except`
* Using conditionals with comparison operators
* Performing basic mathematical calculations
* Formatting output using f-strings
* Importing and correctly using helper functions from local modules
* Writing clean, testable code

Each exercise reinforces concepts covered in class and mirrors the style of problems you may see on the exam.

---

## Recommended Practice Strategy

1. Open a single exercise folder.
2. Read the exercise README carefully.
3. Set a timer for the suggested time limit.
4. Complete only the required function bodies.
5. Run the tests.
6. Fix any failures.
7. Repeat with another exercise.

Try to complete each exercise within the suggested time range. The goal is both correctness and speed.

---

## Repository Layout

Each exercise is contained in its own folder:

* `coffee_01`
* `loan_02`
* `triangle_03`
* `bmi_04`

Each exercise folder follows the same basic structure:

* A main Python file containing functions you must complete
* A helper utility file that you must import and use
* A test folder containing pytest tests
* A README explaining the specific exercise requirements

The helper utility files are intentionally provided to test whether you correctly import and use external functions. Some tests will patch these helpers to ensure you are calling them properly.

You should not modify any helper files.

---

## Running Tests

From the repository root, run:

```bash
python -m pytest -q
```

All exercises are tested using pytest. The autograder imports your functions directly, so printed messages and return values must match exactly.

---

## Expectations

* Do not change function names.
* Do not change return types.
* Do not modify utility helper files.
* Do not remove required imports.
* Match printed output exactly where specified.
* Only `main()` functions should handle user interaction.

Focus on writing clean, readable, logically correct code.

---

## Final Advice

The best preparation for the exam is repetition under timed conditions.

Write the functions.
Run the tests.
Fix the errors.
Repeat.

Consistency and speed come from practice.