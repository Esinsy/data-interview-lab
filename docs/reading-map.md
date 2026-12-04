# Reading map

Sources per topic, used by Claude when teaching (checked December 2026).


SS = StrataScratch. Learning-path lessons: `https://www.stratascratch.com/learn/comprehensive-sql/<slug>`
and `https://www.stratascratch.com/learn/comprehensive-python/<slug>`.

### By topic

| Topic | SS SQL lessons (slug) | SS pandas lessons (slug) | Official docs | SS blog |
|---|---|---|---|---|
| Filtering & Sorting | `filtering-with-where`, `logical-operators-and-or-not`, `pattern-matching-like-in-between`, `working-with-null`, `sorting-with-order-by`, `limiting-results-with-limit` | `filtering-rows`, `combining-conditions`, `working-with-missing-data`, `sorting-and-limiting-results` | — | — |
| Grouping & Aggregation | `introduction-to-aggregate-functions`, `group-by-fundamentals`, `filtering-groups-with-having`, `null-handling-in-aggregations`, `combining-aggregation-techniques` | `introduction-to-aggregate-methods`, `grouping-data`, `filtering-groups`, `nan-in-aggregations`, `building-complex-analyses` | [PostgreSQL 2.7 Aggregate Functions](https://www.postgresql.org/docs/current/tutorial-agg.html) · [pandas Group by](https://pandas.pydata.org/docs/user_guide/groupby.html) | [SQL Execution Order](https://www.stratascratch.com/blog/sql-execution-order-explained) |
| Joins & Merging (incl. EXISTS) | `understanding-table-relationships`, `combining-results-with-union`, `inner-join-fundamentals`, `left-and-right-outer-joins`, `full-outer-join`, `cross-join`, `self-joins`, `joining-multiple-tables` | `understanding-dataframe-relationships`, `combining-dataframes-with-concat`, `inner-merge`, `left-and-right-merge`, `outer-merge`, `cross-merge`, `self-merges`, `merging-multiple-dataframes` | [PostgreSQL 2.6 Joins](https://www.postgresql.org/docs/current/tutorial-join.html) · [PostgreSQL 9.25 Subquery Expressions (EXISTS, NOT IN)](https://www.postgresql.org/docs/current/functions-subquery.html) · [pandas Merge, join, concatenate](https://pandas.pydata.org/docs/user_guide/merging.html) | [SQL JOIN Interview Questions](https://www.stratascratch.com/blog/sql-join-interview-questions) · [How SQL EXISTS Works](https://www.stratascratch.com/blog/how-sql-exists-works) |
| Conditional Logic & Pivots | `conditional-aggregation-with-case-when` | `conditional-aggregation`, `reshaping-data` | [pandas Reshaping and pivot tables](https://pandas.pydata.org/docs/user_guide/reshaping.html) | — |
| Date & Time | `date-time-data-types-and-extraction`, `date-arithmetic-and-truncation`, `combining-functions` | `datetime-extraction`, `date-arithmetic-and-periods`, `combining-techniques` | [PostgreSQL 9.9 Date/Time Functions](https://www.postgresql.org/docs/current/functions-datetime.html) · [pandas Time series](https://pandas.pydata.org/docs/user_guide/timeseries.html) | — |
| Strings | `string-functions`, `pattern-matching-and-string-splitting` | `string-methods`, `pattern-matching-and-splitting` | [pandas Working with text data](https://pandas.pydata.org/docs/user_guide/text.html) | [Using SQL Regex to Classify and Filter Messy Data](https://www.stratascratch.com/blog/using-sql-regex-to-classify-and-filter-messy-data) |
| CTEs & Subqueries (multi-step) | `understanding-subqueries`, `cte-fundamentals`, `building-with-multiple-ctes`, `cte-patterns-for-common-problems` | `step-by-step-analysis`, `the-transform-pattern`, `chaining-analysis-steps`, `patterns-for-common-problems`, `custom-logic-with-apply` | [PostgreSQL 7.8 WITH Queries (CTEs)](https://www.postgresql.org/docs/current/queries-with.html) | [Microsoft SQL Interview Questions](https://www.stratascratch.com/blog/microsoft-sql-interview-questions) (step-by-step approach with CTEs) |
| Window Functions & Ranking | `introduction-to-window-functions`, `partition-by-and-ranking-functions`, `lag-and-lead`, `aggregate-window-functions`, `window-frames-and-advanced-patterns` | `introduction-to-window-operations`, `ranking`, `comparing-adjacent-rows`, `cumulative-and-running-calculations`, `advanced-window-patterns` | [PostgreSQL 3.5 Window Functions](https://www.postgresql.org/docs/current/tutorial-window.html) · [pandas Windowing operations](https://pandas.pydata.org/docs/user_guide/window.html) | [The Ultimate Guide to SQL Window Functions](https://www.stratascratch.com/blog/the-ultimate-guide-to-sql-window-functions) |
| Percentages & Ratios | `conditional-aggregation-with-case-when`, `combining-aggregation-techniques` | `conditional-aggregation`, `building-complex-analyses` | — | — |
| Data Cleaning & Missing Values | `working-with-null`, `null-handling-in-aggregations` | `working-with-missing-data`, `nan-in-aggregations` | [pandas Working with missing data](https://pandas.pydata.org/docs/user_guide/missing_data.html) | [Using SQL Regex to Classify and Filter Messy Data](https://www.stratascratch.com/blog/using-sql-regex-to-classify-and-filter-messy-data) |

### For every topic (interview method, AI era, analyses)

| When | Read | Why |
|---|---|---|
| Before the first question | [SQL Execution Order Explained](https://www.stratascratch.com/blog/sql-execution-order-explained) | The order behind most SQL errors and aliases |
| Before the first question | [How AI Changed the Data Science Interview](https://www.stratascratch.com/blog/how-ai-changed-the-data-science-interview) | Reviewing AI code, semantic judgement, "why" explanations |
| Before the first Medium SQL question | [Microsoft SQL Interview Questions](https://www.stratascratch.com/blog/microsoft-sql-interview-questions) | The step-by-step solving approach used in `/solve` |
| Before the pandas side | [Python Pandas Interview Questions for Data Science](https://www.stratascratch.com/blog/python-pandas-interview-questions-for-data-science) and [Part 2](https://stratascratch.com/blog/python-pandas-interview-questions-for-data-science-part-2) | The pandas question categories |
| Before Debug-AI-Code | [AI in Data Science: How Experts Decide What to Automate](https://www.stratascratch.com/blog/ai-in-data-science-how-experts-decide-what-to-automate) | What to trust AI with and what stays my decision |
| Before mini-analyses | [StrataScratch Mini Analyses](https://www.stratascratch.com/blog/what-are-mini-analyses) | Messy data; the naive answer is usually wrong |
| Before data projects | [Data Project and Mini-Analysis Grader](https://www.stratascratch.com/blog/data-project-and-mini-analysis-grader-and-evaluator) | How submissions are scored (rigor, reasoning, no leakage) |
| Overview, once | [40+ Data Science Interview Questions From Top Companies](https://www.stratascratch.com/blog/40-data-science-interview-questions-from-top-companies) | The question families: coding, modeling & ML, non-coding |
| Setup, once | [How to Connect StrataScratch to Claude Using an MCP Connector](https://www.stratascratch.com/blog/how-to-connect-stratascratch-to-claude-using-an-mcp-connector) | Connector tools and limits |

Books for depth when a topic needs more than a lesson: McKinney, *Python for Data Analysis* (pandas),
from my library in `ai-engineering-roadmap/_books`.

