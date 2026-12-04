# data-interview-lab

pandas and SQL interview practice on [StrataScratch](https://www.stratascratch.com/), written up like real work:
for every question, the business context, my approach, my solution and how I would explain the result.

By **Esin Secil Comak**, data scientist (AI Engineer / AI Data Engineer track) ·
[GitHub](https://github.com/Esinsy) · [LinkedIn](https://www.linkedin.com/in/esinscomak/)

## How I work
I write every solution myself. [Claude Code](https://docs.claude.com/en/docs/claude-code/overview) is my tutor:
it explains each topic, shows the solving steps and checks my code (rules in [`CLAUDE.md`](CLAUDE.md)).
StrataScratch question text and data are not copied here; each write-up links to the question.

## Plan
The next step is the first unchecked line.

**1. pandas learning path** (Comprehensive Python) — `/learn python <slug>` → exercises on the site → `/pull`
- [ ] Module 1: DataFrame Fundamentals (6 lessons)
- [ ] Module 2: Aggregation & Grouping (6)
- [ ] Module 3: Combining DataFrames (8)
- [ ] Module 4: Multi-Step Analysis (6)
- [ ] Module 5: Dates, Strings & Logic (5)
- [ ] Module 6: Window Operations (5)

**2. pandas interview questions** — `/solve` → `/check` → `/ship`
- [ ] Easy, by topic: filtering → aggregation → merging → dates & strings → windows
- [ ] Medium, same order

**3. SQL learning path** (Comprehensive SQL; lesson 1.1 done, 1.2 started)
- [ ] Module 1: SQL Foundations (8 lessons)
- [ ] Module 2: Aggregating & Grouping Data (6)
- [ ] Module 3: Working with Multiple Tables (8)
- [ ] Module 4: Subqueries & CTEs (4)
- [ ] Module 5: Date, Time & Text Functions (5)
- [ ] Module 6: Window Functions (5)

**4. SQL interview questions**
- [ ] Easy, by topic
- [ ] Medium, by topic

**5. Later**
- [ ] Debug-AI-code questions
- [ ] Data projects (8–10)
- [ ] A few Hard questions

## Interview questions solved
| # | Question | Topic | Level | Language |
|---|---|---|---|---|

## Structure
| Folder | What it holds |
|---|---|
| `learn/` | Learning-path lessons: my exercise code (`practice.py` / `practice.sql`) and notes |
| `topics/<topic>/<id>-<slug>/` | One interview question: my solution and the write-up |
| `analyses/` | Data projects (later) |
| `docs/reading-map.md` | Reading sources per topic |

## Run locally
```bash
python3 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt
```

## License
My code is under the [MIT License](LICENSE). Questions belong to StrataScratch and are only linked.
