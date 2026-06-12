from typing import Dict

import pandas as pd
import statsmodels.api as sm
from scipy.stats import chi2


def simple_linear_regression(
    df: pd.DataFrame,
    x_col: str,
    y_col: str
):
    """
    H0: β1 = 0
    H1: β1 ≠ 0
    """

    X = sm.add_constant(df[x_col])

    model = sm.OLS(
        df[y_col],
        X
    ).fit()

    return model

def likelihood_ratio_test(
    reduced_model,
    full_model
) -> Dict:

    lr = 2 * (
        full_model.llf -
        reduced_model.llf
    )

    df = (
        full_model.df_model -
        reduced_model.df_model
    )

    p_value = chi2.sf(
        lr,
        df
    )

    return {
        "lr_statistic": lr,
        "p_value": p_value,
    }

