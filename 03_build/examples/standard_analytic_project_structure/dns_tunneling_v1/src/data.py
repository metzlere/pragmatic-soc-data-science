"""Data loading for dns_tunneling_v1.

This module owns all queries against the upstream data store. Nothing
else in the project should talk to the SIEM directly.
"""
from datetime import datetime
from typing import List

import pandas as pd

# A real implementation would import the team's SIEM client here.
# from corp_siem import SiemClient


def load_dns_queries(
    source_table: str,
    resolvers: List[str],
    start: datetime,
    end: datetime,
) -> pd.DataFrame:
    """
    Load raw DNS query events for the four corporate recursive resolvers
    over a given time window.

    Parameters
    ----------
    source_table : str
        Fully qualified source table (e.g., "dns.queries").
    resolvers : list of str
        IP addresses of the corporate recursive resolvers to scope to.
    start : datetime
        Inclusive start of the query window (UTC).
    end : datetime
        Exclusive end of the query window (UTC).

    Returns
    -------
    pd.DataFrame
        Raw DNS query rows with at least the following columns:
        timestamp, source_ip, source_host, query_name, parent_domain,
        record_type, response_code.
    """
    # Placeholder. A real implementation would issue a query against the
    # SIEM for the given window scoped to the configured resolvers.
    raise NotImplementedError(
        "Wire this to the team's SIEM client before running in production."
    )


def load_host_baseline(
    source_table: str,
    resolvers: List[str],
    end: datetime,
    baseline_window_days: int,
) -> pd.DataFrame:
    """
    Load the per-host, per-parent-domain baseline aggregates over the
    last `baseline_window_days` days.

    Parameters
    ----------
    source_table : str
        Fully qualified source table.
    resolvers : list of str
        IP addresses of the corporate recursive resolvers.
    end : datetime
        Exclusive end of the baseline window (UTC).
    baseline_window_days : int
        Number of days of history to include in the baseline.

    Returns
    -------
    pd.DataFrame
        Baseline aggregates with columns:
        source_host, parent_domain, query_count_p99,
        unique_subdomain_count_p99.
    """
    raise NotImplementedError(
        "Wire this to the team's SIEM client before running in production."
    )
