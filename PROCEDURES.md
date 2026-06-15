## Exam Practice: Completion Procedures

These exercises are for exam preparation and function based practice.

They are not graded assignments. You do not need to submit them unless you want to push your progress to GitHub for backup or tracking purposes.

---

## How to Work Through the Exercises

1. Open one exercise folder at a time:

   * `coffee_01`
   * `loan_02`
   * `triangle_03`
   * `bmi_04`

2. Read the exercise README carefully.

   * `COFFEE_README.md`
   * `LOAN_README.md`
   * `TRIANGLE_README.md`
   * `BMI_README.md`

3. Complete the required functions in the corresponding Python file:

   * `coffee.py`
   * `loan.py`
   * `triangle.py`
   * `bmi.py`

4. Follow the suggested time limit for each exercise to simulate exam conditions.

---

## Running the Programs

You can run any exercise manually from the repository root:

```bash
python -m coffee_01.coffee
python -m loan_02.loan
python -m triangle_03.triangle
python -m bmi_04.bmi
```

These interactive programs are optional. The primary goal is writing correct functions.

---

## Running Automated Tests

From the repository root:

```bash
python -m pytest -q
```

To run tests for a single exercise:

```bash
python -m pytest coffee_01
python -m pytest loan_02
python -m pytest triangle_03
python -m pytest bmi_04
```

Tests will:

* Import your functions directly
* Check return values
* Check printed output where required
* Verify that you are correctly importing and using helper functions

---

## General Practice Tips

* Treat each exercise like an exam question.
* Set a timer and complete it without outside help.
* Run tests after finishing each exercise.
* Fix all failures before moving on.
* Repeat exercises to improve speed and confidence.

Even though these are not graded, pushing your work to GitHub is recommended so you do not lose progress.

---

## Saving Your Work

If you want to back up your practice work:

### VS Code

Source Control tab
Stage changes
Enter a commit message
Commit
Push or Sync

### Terminal

```bash
git add -A
git commit -m "practice update"
git push
```

---

## Important Notes

* These exercises are for practice only.
* They are not collected or graded automatically.
* You may push your progress if you would like to save it.
* Do not modify helper utility files.
* Only complete the required function bodies.

The goal is speed, accuracy, and comfort with writing functions under time constraints.
