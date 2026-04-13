"""Feature engineering for dns_tunneling_v1.

Each feature is a function. Features that are also useful to other
analytics belong in the team's shared feature catalog. Anything specific
to this analytic stays here.
"""
import math
from collections import Counter

import pandas as pd


def shannon_entropy(s: str) -> float:
    """
    Compute the Shannon entropy of a string.

    Parameters
    ----------
    s : str
        Input string (typically a DNS subdomain).

    Returns
    -------
    float
        Shannon entropy in bits.
    """
    if not s:
        return 0.0
    counts = Counter(s)
    length = len(s)
    return -sum((c / length) * math.log2(c / length) for c in counts.values())


def compute_features(events: pd.DataFrame) -> pd.DataFrame:
    """
    Aggregate raw DNS events into per-(host, parent_domain, day) feature rows.

    Parameters
    ----------
    events : pd.DataFrame
        Raw DNS events from `data.load_dns_queries`.

    Returns
    -------
    pd.DataFrame
        One row per (source_host, parent_domain, day) with feature columns:
        query_count, unique_subdomain_count, mean_subdomain_entropy,
        nxdomain_ratio, dominant_record_types.
    """
    events = events.copy()
    events["day"] = events["timestamp"].dt.floor("D")
    events["subdomain"] = events["query_name"].str.split(".").str[0]
    events["subdomain_entropy"] = events["subdomain"].fillna("").map(shannon_entropy)
    events["is_nxdomain"] = events["response_code"].eq("NXDOMAIN")

    grouped = events.groupby(["source_host", "parent_domain", "day"])
    features = grouped.agg(
        query_count=("query_name", "size"),
        unique_subdomain_count=("query_name", "nunique"),
        mean_subdomain_entropy=("subdomain_entropy", "mean"),
        nxdomain_ratio=("is_nxdomain", "mean"),
        dominant_record_types=("record_type", lambda s: list(s.value_counts().head(2).index)),
    ).reset_index()

    return features
