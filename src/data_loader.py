"""
Data loading utilities.

Author: Ayush Sahu
"""

from pathlib import Path
from typing import Dict

import pandas as pd


from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "raw"


def load_csv(filename: str) -> pd.DataFrame:
    """
    Load a CSV file.

    Parameters
    ----------
    filename : str
        CSV filename.

    Returns
    -------
    pd.DataFrame
    """
    return pd.read_csv(DATA_DIR / filename)


def load_all_datasets() -> Dict[str, pd.DataFrame]:
    """
    Load all project datasets.

    Returns
    -------
    Dict[str, pd.DataFrame]
    """

    return {
        "matches": load_csv("matches.csv"),
        #"innings": load_csv("innings_summary.csv"),
        "batting": load_csv("batting_stats.csv"),
        "bowling": load_csv("bowling_stats.csv"),
        "squads": load_csv("squads.csv"),
        "venues": load_csv("venues.csv"),
        "points": load_csv("points_table.csv"),
        "deliveries": load_csv("deliveries.csv"),
    }