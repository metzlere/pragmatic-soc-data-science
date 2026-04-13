"""End-to-end pipeline for dns_tunneling_v1.

Stays short and readable. Anything that grows belongs in one of the
other modules.
"""
from datetime import datetime, timedelta

import pandas as pd

from .config import load_config
from .data import load_dns_queries, load_host_baseline
from .detection import apply_rarity_gate, score_features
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
    end = datetime.utcnow().replace(hour=0, minute=0, second=0, microsecond=0)
    start = end - timedelta(days=config["inputs"]["detection_window_days"])

    events = load_dns_queries(
        source_table=config["inputs"]["source_table"],
        resolvers=config["inputs"]["resolvers"],
        start=start,
        end=end,
    )

    features = compute_features(events)

    parent_domain_top_counts = events.groupby("parent_domain").size()
    features = apply_rarity_gate(
        features,
        parent_domain_top_counts=parent_domain_top_counts,
        top_n=config["filters"]["parent_domain_allowlist_topN"],
        static_allowlist=config["filters"]["parent_domain_allowlist_static"],
    )

    baseline = load_host_baseline(
        source_table=config["inputs"]["source_table"],
        resolvers=config["inputs"]["resolvers"],
        end=start,
        baseline_window_days=config["inputs"]["baseline_window_days"],
    )

    scored = score_features(features, baseline, config)
    alerts = format_alerts(scored, config)
    return alerts
