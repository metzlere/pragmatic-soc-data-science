"""Feature engineering for the analytic.

Each feature is a function. Where a feature already lives in the team's
shared feature catalog, import it from there instead of redefining it.
"""
import pandas as pd


def compute_features(events: pd.DataFrame) -> pd.DataFrame:
    """
    Compute the feature set for the analytic.

    Parameters
    ----------
    events : pd.DataFrame
        Raw events from `data.load_events`.

    Returns
    -------
    pd.DataFrame
        One row per detection unit (e.g., per host per window) with
        feature columns attached.
    """
    raise NotImplementedError("Implement feature computation for this analytic.")
