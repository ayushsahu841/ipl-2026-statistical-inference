"""
Main execution script.

IPL 2026 Statistical Inference Project
"""

from src.data_loader import load_all_datasets
from src.statistical_tests import (
    z_test_mean,
)


def main() -> None:
    """
    Run project pipeline.
    """

    print("=" * 50)
    print("IPL 2026 Statistical Inference")
    print("=" * 50)

    datasets = load_all_datasets()

    print("\nDatasets Loaded Successfully\n")

    for name, df in datasets.items():
        print(f"{name:<15} Shape: {df.shape}")

    print("\n" + "=" * 50)
    print("H1: First Innings Mean Score Z-Test")
    print("=" * 50)

    matches = datasets["matches"]

    result = z_test_mean(
        sample=matches["first_ings_score"].dropna(),
        mu0=160,
        sigma=40,
    )

    print(f"Z Statistic : {result['statistic']:.4f}")
    print(f"P-value     : {result['p_value']:.6f}")

    ci = result["confidence_interval"]

    print(
        f"95% CI      : ({ci[0]:.2f}, {ci[1]:.2f})"
    )

    if result["p_value"] < 0.05:
        print("\nDecision    : Reject H0")
    else:
        print("\nDecision    : Fail to Reject H0")


if __name__ == "__main__":
    main()