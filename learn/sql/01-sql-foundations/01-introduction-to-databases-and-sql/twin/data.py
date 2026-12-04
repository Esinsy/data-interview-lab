"""Toy data for the twin question: a podcast app's episode catalog (one row per episode)."""
import pandas as pd

episodes = pd.DataFrame(
    {
        "episode_id": [101, 102, 103, 104, 105, 106, 107, 108],
        "show_name": ["Data Bites", "Data Bites", "Pipeline Talk", "Pipeline Talk",
                      "Model Room", "Model Room", "Model Room", "Data Bites"],
        "episode_title": ["Why NULL is not zero", "Joins without tears", "Airflow in 20 minutes",
                          "dbt for analysts", "Picking a baseline", "Leakage stories",
                          "Evals for LLM apps", "Window functions 101"],
        "host": ["Ana", "Ana", "Kemal", None, "Lena", "Lena", None, "Ana"],
        "duration_seconds": [1500, 1980, 1200, 2700, 1860, 2220, 3000, 1500],
        "release_date": pd.to_datetime(["2024-01-08", "2024-01-15", "2024-01-10", "2024-01-24",
                                        "2024-02-01", "2024-02-08", "2024-02-15", "2024-01-22"]),
    }
)
