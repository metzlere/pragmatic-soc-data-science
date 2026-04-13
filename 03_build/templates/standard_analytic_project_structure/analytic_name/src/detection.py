"""Core detection logic for the analytic.

This is the only file that should know what method (counting, statistical,
clustering, supervised model, etc.) is being applied. Everything upstream
deals in raw data and features. Everything downstream deals in scored rows.
"""
import pandas as pd


def score(features: pd.DataFrame, config: dict) -> pd.DataFrame:
    """
    Apply the detection method to scored features.

    Parameters
    ----------
    features : pd.DataFrame
        Feature rows from `features.compute_features`.
    config : dict
        Analytic configuration (thresholds, parameters, etc.).

    Returns
    -------
    pd.DataFrame
        Features with a `score` column attached and any rows that should
        be considered for alerting flagged.
    """
    raise NotImplementedError("Implement detection logic for this analytic.")
