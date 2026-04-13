"""Output formatting for the analytic.

The output schema lives here and must match the schema documented in
`docs/analytic_design_doc.md`. If you change one, change the other.
"""
import pandas as pd


def format_alerts(scored: pd.DataFrame, config: dict) -> pd.DataFrame:
    """
    Convert scored detection rows into the analytic's alert schema.

    Parameters
    ----------
    scored : pd.DataFrame
        Output of `detection.score`.
    config : dict
        Analytic configuration.

    Returns
    -------
    pd.DataFrame
        Alerts in the documented output schema, ready to be written
        to the alert destination.
    """
    raise NotImplementedError("Implement output formatting for this analytic.")
