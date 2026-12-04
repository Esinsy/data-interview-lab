# Twin: Podcast catalog for the app's "Browse" screen

**Pattern:** select specific columns (`SELECT … FROM`) · **Lesson:** [Introduction to Databases & SQL](https://www.stratascratch.com/learn/comprehensive-sql/introduction-to-databases-and-sql)

## Task
A podcast app keeps one row per episode in the `episodes` table
(`episode_id`, `show_name`, `episode_title`, `host`, `duration_seconds`, `release_date`).

The product team is building a "Browse" screen. It needs **every episode** with exactly three
columns, in this order: **show name, episode title, host**. Nothing else, no sorting required.

Write it twice:
- **SQL** in [`solution.sql`](solution.sql): a plain query that reads from the table `episodes`.
- **pandas** in [`solution.py`](solution.py): `select_episodes(episodes)` takes the DataFrame and returns the result.

**Twist:** some episodes have no host yet. The screen must still show them.

## Expected result
8 rows × 3 columns (`show_name`, `episode_title`, `host`); 2 rows have an empty host.

## Run
```bash
python tools/run_sql.py learn/sql/01-sql-foundations/01-introduction-to-databases-and-sql/twin   # see my SQL result
pytest learn/sql/01-sql-foundations/01-introduction-to-databases-and-sql/twin                    # test SQL + pandas
```

## My note
<!-- 1–2 lines in my words: what the twist was and how I handled it -->
