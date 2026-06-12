"""
Visualization Suite
"""

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd


def score_distribution(
    scores: pd.Series
):
    plt.figure(figsize=(8, 5))

    sns.histplot(
        scores,
        kde=True
    )

    plt.title(
        "First Innings Score Distribution"
    )

    plt.xlabel("Runs")
    plt.ylabel("Frequency")

    plt.tight_layout()
    plt.show()

def team_ranking_chart(
    ranking_df: pd.DataFrame
):
    ranking_df = ranking_df.sort_values(
        "Composite",
        ascending=False
    )

    plt.figure(figsize=(10, 6))

    sns.barplot(
        data=ranking_df,
        x="Team",
        y="Composite"
    )

    plt.title(
        "IPL 2026 Team Composite Rankings"
    )

    plt.tight_layout()
    plt.show()

