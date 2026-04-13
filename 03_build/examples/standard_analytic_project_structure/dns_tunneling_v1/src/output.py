"""Output formatting for dns_tunneling_v1.

The output schema lives here and must match `docs/analytic_design_doc.md`.
If you change one, change the other.
"""
import hashlib

import pandas as pd

REQUIRED_FIELDS = [
    "alert_id",
    "source_host",
    "source_ip",
    "parent_domain",
    "time_window",
    "score",
    "evidence",
    "pivot_query",
]


def _alert_id(host: str, parent_domain: str, day: pd.Timestamp) -> str:
    """Stable hash of (host, parent_domain, day) used as the alert id."""
    raw = f"{host}|{parent_domain}|{day.isoformat()}"
    return hashlib.sha256(raw.encode()).hexdigest()[:16]


def _pivot_query(host: str, parent_domain: str, day: pd.Timestamp) -> str:
    """Build the SIEM pivot query string for an alert."""
    return (
        f"index=dns source_host={host} parent_domain={parent_domain} "
        f"earliest={day.isoformat()} latest={(day + pd.Timedelta(days=1)).isoformat()}"
    )


def format_alerts(scored: pd.DataFrame, config: dict) -> pd.DataFrame:
    """
    Convert scored detection rows into the analytic's alert schema.

    Parameters
    ----------
    scored : pd.DataFrame
        Output of `detection.score_features`, including the `qualifies` flag.
    config : dict
        Analytic configuration dictionary.

    Returns
    -------
    pd.DataFrame
        Alerts in the documented output schema, ready to be written to
        the alert destination. Capped at `output.alert_volume_cap`.
    """
    qualifying = scored[scored["qualifies"]].copy()
    qualifying = qualifying.sort_values("score", ascending=False)

    alerts = pd.DataFrame()
    alerts["alert_id"] = qualifying.apply(
        lambda r: _alert_id(r["source_host"], r["parent_domain"], r["day"]), axis=1
    )
    alerts["source_host"] = qualifying["source_host"]
    alerts["source_ip"] = qualifying.get("source_ip", pd.Series(dtype=str))
    alerts["parent_domain"] = qualifying["parent_domain"]
    alerts["time_window"] = qualifying["day"].dt.strftime("%Y-%m-%d")
    alerts["score"] = qualifying["score"].round(3)
    alerts["evidence"] = qualifying.apply(
        lambda r: {
            "query_count": int(r["query_count"]),
            "unique_subdomain_count": int(r["unique_subdomain_count"]),
            "mean_subdomain_entropy": round(float(r["mean_subdomain_entropy"]), 3),
            "nxdomain_ratio": round(float(r["nxdomain_ratio"] or 0.0), 3),
            "dominant_record_types": list(r["dominant_record_types"] or []),
        },
        axis=1,
    )
    alerts["pivot_query"] = qualifying.apply(
        lambda r: _pivot_query(r["source_host"], r["parent_domain"], r["day"]), axis=1
    )

    cap = config["output"]["alert_volume_cap"]
    return alerts.head(cap).reset_index(drop=True)
