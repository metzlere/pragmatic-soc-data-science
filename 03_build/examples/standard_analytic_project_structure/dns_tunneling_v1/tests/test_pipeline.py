"""Integration smoke test for dns_tunneling_v1.

Feeds a small synthetic sample through the feature, detection, and
output stages and asserts that the output has the expected shape and
required fields. The bar is "this breaks loudly when something is
wrong," not test coverage.
"""
from datetime import datetime

import pandas as pd

from src.detection import score_features
from src.features import compute_features
from src.output import REQUIRED_FIELDS, format_alerts


def _sample_events() -> pd.DataFrame:
    """Build a small synthetic event frame with one tunneling-shaped host."""
    base_ts = datetime(2026, 4, 1, 12, 0, 0)
    rows = []
    # Tunneling-shaped traffic: many high-entropy subdomains, NXDOMAINs, TXT.
    for i in range(500):
        rows.append(
            {
                "timestamp": pd.Timestamp(base_ts) + pd.Timedelta(seconds=i),
                "source_ip": "10.10.5.42",
                "source_host": "WIN-FIN-2841",
                "query_name": f"k7d{i:04x}q9zf2ab.unusual-domain-example.net",
                "parent_domain": "unusual-domain-example.net",
                "record_type": "TXT",
                "response_code": "NXDOMAIN",
            }
        )
    # Quiet baseline traffic.
    for i in range(20):
        rows.append(
            {
                "timestamp": pd.Timestamp(base_ts) + pd.Timedelta(seconds=i),
                "source_ip": "10.10.5.99",
                "source_host": "WIN-HR-0001",
                "query_name": f"www.example.com",
                "parent_domain": "example.com",
                "record_type": "A",
                "response_code": "NOERROR",
            }
        )
    return pd.DataFrame(rows)


def _sample_baseline() -> pd.DataFrame:
    return pd.DataFrame(
        [
            {
                "source_host": "WIN-FIN-2841",
                "parent_domain": "unusual-domain-example.net",
                "query_count_p99": 5,
                "unique_subdomain_count_p99": 3,
            },
            {
                "source_host": "WIN-HR-0001",
                "parent_domain": "example.com",
                "query_count_p99": 200,
                "unique_subdomain_count_p99": 10,
            },
        ]
    )


def _sample_config() -> dict:
    return {
        "detection": {
            "score_threshold": 0.5,
            "min_event_count": 100,
            "feature_weights": {
                "query_count_zscore": 0.25,
                "unique_subdomain_count_zscore": 0.20,
                "mean_subdomain_entropy": 0.25,
                "nxdomain_ratio": 0.20,
                "unusual_record_type_share": 0.10,
            },
        },
        "output": {"alert_volume_cap": 50},
    }


def test_pipeline_smoke() -> None:
    events = _sample_events()
    features = compute_features(events)
    scored = score_features(features, _sample_baseline(), _sample_config())
    alerts = format_alerts(scored, _sample_config())

    assert set(REQUIRED_FIELDS).issubset(alerts.columns)
    assert (alerts["source_host"] == "WIN-FIN-2841").any()
    assert (alerts["score"] >= 0.5).all()
