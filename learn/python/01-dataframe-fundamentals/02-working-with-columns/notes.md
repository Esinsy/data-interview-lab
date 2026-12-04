# Working with Columns

Lesson: [Comprehensive Python – Working with Columns](https://www.stratascratch.com/learn/comprehensive-python/working-with-columns)

## Exercises
1. Rename Department and Salary — `rename` after a selection.
2. Add a Daily Salary Column — a computed column from division.
3. Calculate a Salary Bonus — a computed column from two columns.
4. Build a Display Label — join text columns with `+`.
5. Select Order Details — one column as a DataFrame.
6. Get Unique Order Details — `drop_duplicates()` on one column.
7. Unique Customer-Product Pairs — `drop_duplicates()` on two columns.
8. Rename Inspection Columns — `rename` with a readable name.
9. Find Unique Grades — distinct values of one column.

My solutions: [practice.py](practice.py)

## What I learned
- `df.rename(columns={"old": "New"})` returns a new DataFrame; the original keeps its names.
- A wrong old name in `rename` is silently ignored; `errors="raise"` turns it into a `KeyError`.
- Chain `rename` after the selection (`df[[...]].rename(...)`); do not assign it to `df[[...]]`,
  which tries to overwrite the column values and fails when the shapes differ.
- `df["new"] = df["a"] * df["b"]` is vectorized: one line, every row, no loop.
- `+` joins text columns; convert numbers first with `.astype(str)`, or `+` raises a `TypeError`.
- `drop_duplicates()` compares the whole row of the selected columns, with an exact match
  (`"Shoes"` and `"Shoes "` are different).
- `df["col"].unique()` returns an array; `df[["col"]].drop_duplicates()` keeps a DataFrame.
