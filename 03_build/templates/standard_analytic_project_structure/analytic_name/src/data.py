"""Data loading for the analytic.

This module owns all input queries. Nothing else in the project should
talk to the upstream data store directly.
"""
import pandas as pd


def load_events(source_table: str, start, end) -> pd.DataFrame:
    """
    Load raw events from the source table for a given time window.

    Parameters
    ----------
    source_table : str
        Fully qualified source table or sourcetype.
    start : datetime
        Inclusive start of the query window.
    end : datetime
        Exclusive end of the query window.

    Returns
    -------
    pd.DataFrame
        Raw events for the window.
    """
    raise NotImplementedError("Implement the source query for this analytic.")
