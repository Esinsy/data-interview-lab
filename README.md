# data-interview-lab

SQL (PostgreSQL) and pandas interview practice on [StrataScratch](https://platform.stratascratch.com/coding),
one topic at a time: I study the topic, then solve the coding questions on it in both languages.

By **Esin Secil Comak**, data scientist (AI Engineer / AI Data Engineer track) ·
[GitHub](https://github.com/Esinsy) · [LinkedIn](https://www.linkedin.com/in/esinscomak/)

## How I work
I write every solution myself. [Claude Code](https://docs.claude.com/en/docs/claude-code/overview) is my tutor:
it teaches the topic from the sources below and points me to the questions (rules in [`CLAUDE.md`](CLAUDE.md)).
StrataScratch question text and data are not copied here; each write-up links to the question.

## Plan
One topic at a time: **study** (book / docs) → **practice** (StrataScratch coding questions, Easy then Medium,
each solved in PostgreSQL and Python) → **save**. The current topic is the first unchecked line.

| ✓ | Topic | pandas: McKinney, *Python for Data Analysis* 3e | SQL: PostgreSQL docs |
|---|---|---|---|
| [ ] | 1. Filtering and sorting | [Ch 5](https://wesmckinney.com/book/pandas-basics.html): indexing, selection, filtering; sorting and ranking | [WHERE](https://www.postgresql.org/docs/current/queries-table-expressions.html#QUERIES-WHERE) · [ORDER BY / LIMIT](https://www.postgresql.org/docs/current/queries-order.html) |
| [ ] | 2. Missing data | [Ch 7.1](https://wesmckinney.com/book/data-cleaning.html): handling missing data | [NULL comparisons](https://www.postgresql.org/docs/current/functions-comparison.html) · [COALESCE](https://www.postgresql.org/docs/current/functions-conditional.html) |
| [ ] | 3. Duplicates and data cleaning | [Ch 7.2](https://wesmckinney.com/book/data-cleaning.html): removing duplicates, replacing values | [DISTINCT](https://www.postgresql.org/docs/current/queries-select-lists.html) |
| [ ] | 4. Aggregation and grouping | [Ch 10](https://wesmckinney.com/book/data-aggregation.html): GroupBy, aggregation | [Aggregates](https://www.postgresql.org/docs/current/tutorial-agg.html) · [GROUP BY / HAVING](https://www.postgresql.org/docs/current/queries-table-expressions.html#QUERIES-GROUP) |
| [ ] | 5. Joins and merging | [Ch 8.2](https://wesmckinney.com/book/data-wrangling.html): combining and merging | [Joins](https://www.postgresql.org/docs/current/tutorial-join.html) · [EXISTS / IN](https://www.postgresql.org/docs/current/functions-subquery.html) |
| [ ] | 6. Conditional logic and pivots | [Ch 8.3](https://wesmckinney.com/book/data-wrangling.html) reshaping · [Ch 10](https://wesmckinney.com/book/data-aggregation.html) pivot tables | [CASE](https://www.postgresql.org/docs/current/functions-conditional.html) |
| [ ] | 7. Dates and time | [Ch 11](https://wesmckinney.com/book/time-series.html): time series | [Date/time functions](https://www.postgresql.org/docs/current/functions-datetime.html) |
| [ ] | 8. Strings | [Ch 7.4](https://wesmckinney.com/book/data-cleaning.html): string manipulation | [String functions](https://www.postgresql.org/docs/current/functions-string.html) |
| [ ] | 9. Multi-step: subqueries, CTEs, apply/transform | [Ch 10](https://wesmckinney.com/book/data-aggregation.html): apply, group transforms | [WITH (CTEs)](https://www.postgresql.org/docs/current/queries-with.html) |
| [ ] | 10. Window functions and ranking | [Ch 11](https://wesmckinney.com/book/time-series.html): moving window functions · [Ch 5](https://wesmckinney.com/book/pandas-basics.html) ranking | [Window tutorial](https://www.postgresql.org/docs/current/tutorial-window.html) · [Window functions](https://www.postgresql.org/docs/current/functions-window.html) |

Later: Debug-AI-code questions, data projects, a few Hard questions.

## Questions solved
| # | Question | Topic | Level | PostgreSQL | Python |
|---|---|---|---|---|---|

## Structure
| Folder | What it holds |
|---|---|
| `topics/<topic>/<id>-<slug>/` | One question: `solution.sql`, `solution.py`, write-up |
| `docs/topic-questions.md` | Questions picked for each topic (links only) |
| `docs/reading-map.md` | Extra reading |

## License
My code is under the [MIT License](LICENSE). Questions belong to StrataScratch and are only linked.
