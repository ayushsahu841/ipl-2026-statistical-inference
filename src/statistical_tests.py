"""
Statistical inference functions.

All functions return:
- Test statistic
- p-value
- Confidence Interval
"""

from typing import Dict, Tuple

import numpy as np
from scipy import stats


def z_test_mean(
    sample: np.ndarray,
    mu0: float,
    sigma: float,
    alpha: float = 0.05
) -> Dict:
    """
    One-sample Z-test.

    H0: μ = μ0
    H1: μ ≠ μ0

    Parameters
    ----------
    sample : ndarray
    mu0 : float
    sigma : float

    Returns
    -------
    Dict
    """

    n = len(sample)
    mean = np.mean(sample)

    z_stat = (mean - mu0) / (sigma / np.sqrt(n))

    p_value = 2 * (1 - stats.norm.cdf(abs(z_stat)))

    margin = stats.norm.ppf(1 - alpha / 2) * sigma / np.sqrt(n)

    ci = (mean - margin, mean + margin)

    return {
        "statistic": z_stat,
        "p_value": p_value,
        "confidence_interval": ci,
    }


def one_sample_t_test(
    sample: np.ndarray,
    mu0: float,
    alternative: str = "greater",
    alpha: float = 0.05,
) -> Dict:
    """
    One-sample t-test.

    H0: μ = μ0

    H1:
    greater : μ > μ0
    less    : μ < μ0
    two-sided : μ ≠ μ0
    """

    t_stat, p_two = stats.ttest_1samp(sample, mu0)

    if alternative == "greater":
        p_value = p_two / 2 if t_stat > 0 else 1 - p_two / 2
    elif alternative == "less":
        p_value = p_two / 2 if t_stat < 0 else 1 - p_two / 2
    else:
        p_value = p_two

    n = len(sample)
    mean = np.mean(sample)
    se = stats.sem(sample)

    ci = stats.t.interval(
        confidence=1 - alpha,
        df=n - 1,
        loc=mean,
        scale=se
    )

    return {
        "statistic": t_stat,
        "p_value": p_value,
        "confidence_interval": ci,
    }

def variance_chi_square_test(
    sample: np.ndarray,
    sigma_sq0: float
) -> Dict:
    """
    Chi-square variance test.

    H0: σ² = σ0²
    H1: σ² ≠ σ0²
    """

    n = len(sample)

    sample_var = np.var(sample, ddof=1)

    chi_stat = (n - 1) * sample_var / sigma_sq0

    p_left = stats.chi2.cdf(chi_stat, n - 1)

    p_value = 2 * min(
        p_left,
        1 - p_left
    )

    return {
        "statistic": chi_stat,
        "p_value": p_value,
    }

def welch_t_test(
    sample1: np.ndarray,
    sample2: np.ndarray
) -> Dict:
    """
    Welch Independent Samples t-test.

    H0: μ1 = μ2
    H1: μ1 ≠ μ2
    """

    t_stat, p_value = stats.ttest_ind(
        sample1,
        sample2,
        equal_var=False
    )

    return {
        "statistic": t_stat,
        "p_value": p_value,
    }

def paired_t_test(
    sample1: np.ndarray,
    sample2: np.ndarray
) -> Dict:
    """
    Paired t-test.

    H0: μ_d = 0
    H1: μ_d ≠ 0
    """

    t_stat, p_value = stats.ttest_rel(
        sample1,
        sample2
    )

    return {
        "statistic": t_stat,
        "p_value": p_value,
    }

def f_test_variance(
    sample1: np.ndarray,
    sample2: np.ndarray
) -> Dict:
    """
    Variance comparison.

    H0: σ1² = σ2²
    H1: σ1² ≠ σ2²
    """

    var1 = np.var(sample1, ddof=1)
    var2 = np.var(sample2, ddof=1)

    f_stat = var1 / var2

    df1 = len(sample1) - 1
    df2 = len(sample2) - 1

    p_value = 2 * min(
        stats.f.cdf(f_stat, df1, df2),
        1 - stats.f.cdf(f_stat, df1, df2)
    )

    return {
        "statistic": f_stat,
        "p_value": p_value,
    }

def binomial_test(
    successes: int,
    trials: int,
    p0: float = 0.5
) -> Dict:
    """
    Exact Binomial Test.

    H0: p = p0
    H1: p ≠ p0
    """

    result = stats.binomtest(
        successes,
        trials,
        p0
    )

    return {
        "p_value": result.pvalue
    }

def poisson_test(
    observed: int,
    expected_lambda: float
) -> Dict:
    """
    Exact Poisson Test.

    H0: λ = λ0
    H1: λ > λ0
    """

    p_value = 1 - stats.poisson.cdf(
        observed - 1,
        expected_lambda
    )

    return {
        "p_value": p_value
    }