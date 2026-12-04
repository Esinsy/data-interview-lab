# Introduction to Python & Pandas

Lesson: [Comprehensive Python – Introduction to Python & Pandas](https://www.stratascratch.com/learn/comprehensive-python/introduction-to-python-and-pandas)

## Exercises
1. Select Two Columns — two name columns as a DataFrame.
2. View All Columns — the whole table.
3. Select Inspection Details — three columns from a wide table.
4. Inspect the Table Shape — rows and columns of a table.

My solutions: [practice.py](practice.py)

## What I learned
- A DataFrame is a table with an index and one dtype per column; text shows as `object` (or `str` in pandas 3).
- `df["col"]` returns a Series; `df[["col_1", "col_2"]]` returns a DataFrame, even for one column.
- The order of names in the list is the order of columns in the result.
- Column names must match exactly (case and underscores), or pandas raises a `KeyError`.
- The last expression in a cell is the output; a DataFrame's name alone returns the whole table.
- `display.max_rows` (default 60) only shortens the printout, never the data.
- `df.shape` is an attribute, not a method: `(rows, columns)`, no `()`.
- Start with `head()`, `shape`, `dtypes`, `info()` and `describe()` before any analysis.
