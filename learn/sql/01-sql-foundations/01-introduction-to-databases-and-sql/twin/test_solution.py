"""Run from the repo root: pytest learn/sql/01-sql-foundations/01-introduction-to-databases-and-sql/twin"""
import sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
ROOT = next(p for p in HERE.parents if (p / "tools" / "run_sql.py").exists())
sys.path.insert(0, str(ROOT / "tools"))
from data import episodes  # noqa: E402
from run_sql import run_sql  # noqa: E402

EXPECTED_COLUMNS = ["show_name", "episode_title", "host"]


def check(result: pd.DataFrame) -> None:
    # exactly the three columns, in the order the product team asked for
    assert list(result.columns) == EXPECTED_COLUMNS
    # one row per episode: nothing filtered out, nothing duplicated
    assert len(result) == len(episodes) == 8
    # episodes without a host are still in the catalog
    assert result["host"].isna().sum() == 2
    # values come straight from the table, row for row
    expected = episodes[EXPECTED_COLUMNS]
    got = result.sort_values("episode_title").reset_index(drop=True)
    want = expected.sort_values("episode_title").reset_index(drop=True)
    pd.testing.assert_frame_equal(got, want, check_dtype=False)


def test_sql():
    check(run_sql(HERE))


def test_pandas():
    from solution import select_episodes

    result = select_episodes(episodes)
    check(result.reset_index(drop=True))
    # the input table must not be changed
    assert list(episodes.columns)[0] == "episode_id"
