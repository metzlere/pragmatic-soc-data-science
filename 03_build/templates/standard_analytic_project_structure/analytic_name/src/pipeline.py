"""End-to-end pipeline for the analytic.

This file should stay short and readable top to bottom. If it grows past
about 30 lines of orchestration, something belongs in one of the other
modules instead.
"""
from datetime import datetime, timedelta

import pandas as pd

from .config import load_config
from .data import load_events
from .detection import score
from .features import compute_features
from .output import format_alerts


def run() -> pd.DataFrame:
    """
    Run the analytic end to end and return the alert frame.

    Returns
    -------
    pd.DataFrame
        Alerts in the documented output schema.
    """
    config = load_config()
    end = datetime.utcnow()
    start = end - timedelta(days=config["inputs"]["detection_window_days"])

    events = load_events(config["inputs"]["source_table"], start, end)
    features = compute_features(events)
    scored = score(features, config)
    alerts = format_alerts(scored, config)
    return alerts
