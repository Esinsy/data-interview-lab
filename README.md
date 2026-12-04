# data-interview-lab

SQL and pandas interview practice on [StrataScratch](https://www.stratascratch.com/), written up like real work:
for every question, the business context, what it measures, my approach, my SQL and pandas solutions,
and how I would explain the result to a stakeholder.

By **Esin Secil Comak**, data scientist (AI Engineer / AI Data Engineer track) ·
[GitHub](https://github.com/Esinsy) · [LinkedIn](https://www.linkedin.com/in/esinscomak/)

## How I work
- I write every solution myself. [Claude Code](https://docs.claude.com/en/docs/claude-code/overview) is my tutor:
  it explains each topic, shows the solving steps, reviews my code and writes a twin question for every
  pattern. The rules it follows are in [`CLAUDE.md`](CLAUDE.md).
- Each question is solved in **SQL and pandas**, then checked against the platform.
- Platform question text, datasets and official solutions are not copied here; each write-up links to the
  question and describes it in my own words.

## Structure
| Folder / file | What it holds |
|---|---|
| `learn/` | StrataScratch learning paths (Comprehensive SQL, Comprehensive Python): my notes and practice per lesson |
| `topics/<topic>/<id>-<slug>/` | One interview question: write-up, `solution.sql`, `solution.py`, twin question |
| `analyses/` | Mini-analyses and data projects: my report and code |
| [`patterns.md`](patterns.md) | Pattern cards: when to use each pattern, SQL vs pandas, traps |
| [`bug-patterns.md`](bug-patterns.md) | Logic bugs I found in code that runs but returns the wrong result |
| `reports/weekly/` | Weekly progress reports |

## Progress

### Learning paths
| Path | Module | Lessons | Done |
|---|---|---|---|
| SQL | 1. SQL Foundations | 8 | 0 |
| SQL | 2. Aggregating & Grouping Data | 6 | 0 |
| SQL | 3. Working with Multiple Tables | 8 | 0 |
| SQL | 4. Subqueries & CTEs | 4 | 0 |
| SQL | 5. Date, Time & Text Functions | 5 | 0 |
| SQL | 6. Window Functions | 5 | 0 |
| Python | 1. DataFrame Fundamentals | 6 | 0 |
| Python | 2. Aggregation & Grouping | 6 | 0 |
| Python | 3. Combining DataFrames | 8 | 0 |
| Python | 4. Multi-Step Analysis | 6 | 0 |
| Python | 5. Dates, Strings & Logic | 5 | 0 |
| Python | 6. Window Operations | 5 | 0 |

### Interview questions
| # | Question | Topic | Level | SQL | pandas | Twin |
|---|---|---|---|---|---|---|

### Analyses and data projects
| Project | Type | Report |
|---|---|---|

## Run locally
```bash
python3 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt
pytest topics/<topic>/<id>-<slug>/twin-<slug>   # one twin at a time
```

## License
My code is under the [MIT License](LICENSE). Questions belong to StrataScratch and are only linked.
