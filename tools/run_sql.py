"""Run a twin's solution.sql on its toy data and print the result (DuckDB, PostgreSQL-like).
Usage (repo root, .venv active):
    python tools/run_sql.py <twin folder>
Every pandas DataFrame defined in <twin folder>/data.py becomes a table with the same name.
"""
import importlib.util
import sys
from pathlib import Path

import duckdb
import pandas as pd


def load_tables(folder: Path) -> dict[str, pd.DataFrame]:
    spec = importlib.util.spec_from_file_location("twin_data", folder / "data.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return {name: value for name, value in vars(module).items() if isinstance(value, pd.DataFrame)}


def run_sql(folder: Path) -> pd.DataFrame:
    con = duckdb.connect()
    for name, df in load_tables(folder).items():
        con.register(name, df)
    query = (folder / "solution.sql").read_text(encoding="utf-8")
    return con.execute(query).df()


if __name__ == "__main__":
    twin = Path(sys.argv[1])
    with pd.option_context("display.max_rows", 50, "display.width", 120):
        print(run_sql(twin))
