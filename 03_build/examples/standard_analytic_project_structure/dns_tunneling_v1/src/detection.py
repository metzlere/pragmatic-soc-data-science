"""Core detection logic for dns_tunneling_v1.

This is the only file that knows the analytic is built on statistical
baselines plus a rarity gate. Everything upstream deals in raw data and
features. Everything downstream deals in scored rows.
"""
import pandas as pd

UNUSUAL_RECORD_TYPES = {"TXT", "NULL"}


def apply_rarity_gate(
    features: pd.DataFrame,
    parent_domain_top_counts: pd.Series,
    top_n: int,
    static_allowlist: list[str],
) -> pd.DataFrame:
    """
    Drop feature rows whose parent domain is in the top N most queried
    parent domains organization-wide, or in the static allowlist.

    Parameters
    ----------
    features : pd.DataFrame
        Feature rows from `features.compute_features`.
    parent_domain_top_counts : pd.Series
        Series of organization-wide query counts per parent domain.
    top_n : int
        Cutoff for the top-N rarity gate.
    static_allowlist : list of str
        Parent domains that should always be excluded.

    Returns
    -------
    pd.DataFrame
        Feature rows with allowlisted parent domains removed.
    """
    top = set(parent_domain_top_counts.nlargest(top_n).index)
    excluded = top.union(static_allowlist)
    return features[~features["parent_domain"].isin(excluded)].copy()


def score_features(features: pd.DataFrame, baseline: pd.DataFrame, config: dict) -> pd.DataFrame:
    """
    Score per-(host, parent_domain, day) feature rows by combining
    z-scored volume features with entropy and NXDOMAIN ratio.

    Parameters
    ----------
    features : pd.DataFrame
        Feature rows from `features.compute_features`.
    baseline : pd.DataFrame
        Per-(host, parent_domain) baseline statistics.
    config : dict
        Analytic configuration dictionary.

    Returns
    -------
    pd.DataFrame
        Feature rows with `score` and `qualifies` columns attached.
    """
    weights = config["detection"]["feature_weights"]
    threshold = config["detection"]["score_threshold"]
    min_count = config["detection"]["min_event_count"]

    df = features.merge(
        baseline,
        on=["source_host", "parent_domain"],
        how="left",
    )

    df["query_count_zscore"] = (
        (df["query_count"] - df["query_count_p99"]).clip(lower=0) / df["query_count_p99"].clip(lower=1)
    ).clip(upper=1.0)
    df["unique_subdomain_count_zscore"] = (
        (df["unique_subdomain_count"] - df["unique_subdomain_count_p99"]).clip(lower=0)
        / df["unique_subdomain_count_p99"].clip(lower=1)
    ).clip(upper=1.0)
    df["unusual_record_type_share"] = df["dominant_record_types"].map(
        lambda types: float(any(t in UNUSUAL_RECORD_TYPES for t in (types or [])))
    )
    df["mean_subdomain_entropy_norm"] = (df["mean_subdomain_entropy"] / 5.0).clip(upper=1.0)

    df["score"] = (
        weights["query_count_zscore"] * df["query_count_zscore"]
        + weights["unique_subdomain_count_zscore"] * df["unique_subdomain_count_zscore"]
        + weights["mean_subdomain_entropy"] * df["mean_subdomain_entropy_norm"]
        + weights["nxdomain_ratio"] * df["nxdomain_ratio"].fillna(0.0)
        + weights["unusual_record_type_share"] * df["unusual_record_type_share"]
    )

    df["qualifies"] = (df["score"] >= threshold) & (df["query_count"] >= min_count)
    return df
