# Analytic Design Doc - Worked Example

> This example continues the DNS exfiltration / C2 use case from Phase 02 (`02_select/examples/use_case_proposal.md`, `02_select/examples/method_justification.md`). Read those first if you want the full context.

## Summary

| Field | Value |
|-------|-------|
| **Analytic Name** | `dns_tunneling_v1` |
| **Source Use Case** | DNS exfiltration / C2 detection on internal recursive resolvers (Phase 02) |
| **Tier / Step** | Tier 2, Step 2 (Statistical Baselines), with a Step 1 rarity component |
| **Archetype** | Query or pipeline analytic (no trained model) |
| **Author** | Example Author, Data Science |
| **Date** | 2026-04-04 |
| **Status** | Validated |
| **Repo / Path** | `analytics/dns_tunneling_v1/` |

## Goal

Surface internal hosts that look like they are using DNS to move data out of the environment or to talk to external command-and-control infrastructure. The detection runs as a daily batch over the four corporate recursive resolvers and emits at most a small handful of triage-ready alerts per day to the Tier 2 queue. The output replaces the existing `dns_subdomain_length_threshold` rule, which produced too much noise to be useful.

## Inputs

| Field | Value |
|-------|-------|
| **Data Sources** | `dns.queries` (internal recursive resolvers only) |
| **Time Windows** | 30-day rolling baseline per host, 1-day detection window |
| **Population Filter** | Internal corporate hosts that resolve through the four recursive resolvers. Excludes VPN concentrator traffic, lab subnets (`10.99.0.0/16`), and the red-team segment. |
| **Volume (approx)** | ~1.2B raw queries/day, reduced to ~80M aggregated rows/day after pre-aggregation by `(source_host, parent_domain, hour)` |
| **Refresh Cadence** | Daily batch, runs at 06:00 UTC against the prior 24 hours |

## Features

| Feature | Derivation | Source | Why It Matters |
|---------|------------|--------|----------------|
| `query_count` | Count of queries for `(host, parent_domain, day)` | `dns.queries` | Tunneling requires sustained volume to move meaningful data |
| `unique_subdomain_count` | Distinct count of full subdomains under the parent domain | `dns.queries` | High cardinality of subdomains is a tunneling tell |
| `mean_subdomain_entropy` | Mean Shannon entropy of subdomain strings (catalog: `subdomain_entropy`) | `dns.queries` | Encoded payloads raise entropy compared to normal subdomain naming |
| `nxdomain_ratio` | Fraction of queries with NXDOMAIN response | `dns.queries` | Many tunneling protocols rely on NXDOMAIN-style channels |
| `record_type_mix` | Distribution over A / AAAA / TXT / NULL / CNAME | `dns.queries` | Heavy TXT or NULL is unusual for normal client traffic |
| `host_baseline_p99` | 99th percentile of `query_count` per `(host, parent_domain)` over the 30-day baseline | derived | Provides the per-host comparison the score is built around |

The first four features are also referenced in the Phase 01 feature catalog. `host_baseline_p99` is specific to this analytic and lives in `src/features.py`.

## Detection Logic

The method is statistical baselining (Tier 2 Step 2) with a Step 1 rarity gate on top. The escalation reasoning is in `02_select/examples/method_justification.md`.

1. Pull the last 24 hours of `dns.queries`, filtered to the four recursive resolvers and excluded populations.
2. Aggregate to `(source_host, parent_domain, hour)` rows.
3. Compute `query_count`, `unique_subdomain_count`, `mean_subdomain_entropy`, `nxdomain_ratio`, and `record_type_mix` for each row.
4. Pull the 30-day baseline for each `(source_host, parent_domain)` pair and compute the host-specific 99th percentile of `query_count`.
5. Apply the rarity gate: drop any `(host, parent_domain)` pair where `parent_domain` is in the top 10,000 most queried domains organization-wide. This is the allowlist for CDNs, ad networks, and obvious benign high-volume traffic.
6. Compute a composite score in `[0, 1]` per row, weighted across the features. Weights are in `config/config.yaml` so they can be tuned without code changes.
7. Aggregate scores up to per-day, per-host, per-parent-domain.
8. Emit alerts where the composite score is at or above `config.detection.score_threshold` (currently 0.83) and `query_count` is at or above `config.detection.min_event_count` (currently 100).

The score threshold and the minimum event count are both configurable. The threshold of 0.83 was chosen during validation by manual review of sample alerts and is documented in the validation plan.

## Output Schema

| Field | Type | Description | Required |
|-------|------|-------------|----------|
| `alert_id` | string | Stable hash of `(source_host, parent_domain, day)` | Yes |
| `source_host` | string | Hostname with CMDB resolution where available | Yes |
| `source_ip` | string | IP if hostname resolution failed | Yes |
| `parent_domain` | string | Registered domain (not full FQDN) | Yes |
| `time_window` | string | ISO 8601 day window the behavior was observed in | Yes |
| `score` | float | Composite anomaly score in `[0, 1]` | Yes |
| `evidence` | object | Feature values that drove the score | Yes |
| `evidence.query_count` | int | | Yes |
| `evidence.unique_subdomain_count` | int | | Yes |
| `evidence.mean_subdomain_entropy` | float | | Yes |
| `evidence.nxdomain_ratio` | float | | Yes |
| `evidence.dominant_record_types` | list[string] | | Yes |
| `enrichment.parent_domain_age_days` | int | From passive DNS, may be null | No |
| `enrichment.parent_domain_asn` | int | | No |
| `enrichment.host_owner_team` | string | From CMDB | No |
| `enrichment.recent_alerts` | int | Count of other SIEM alerts on this host in last 7 days | Yes |
| `pivot_query` | string | Pre-built SIEM query showing the raw queries from this host to this parent domain over the last 24 hours | Yes |

The `pivot_query` field is non-negotiable. The use case proposal explicitly called this out as a deployment blocker.

## Dependencies

- **Data sources:** `dns.queries` (Phase 01 inventory, ID `DS-DNS-001`)
- **Upstream pipelines:** `enrichment.passive_dns` (parent domain age), `enrichment.asn_lookup` (ASN), `cmdb.host_owner` (host owner team)
- **External services:** None at runtime (all enrichment is pre-staged in internal tables)
- **Libraries:** `pandas>=2.0.0,<3.0.0`, `pyyaml>=6.0,<7.0`, `python-dotenv>=1.0.0,<2.0.0`

## Configuration

Everything below lives in `config/config.yaml`:

- `inputs.source_table` and the four-resolver filter
- `inputs.baseline_window_days` (currently 30) and `inputs.detection_window_days` (currently 1)
- `filters.exclude_subnets` and `filters.exclude_hostnames`
- `filters.parent_domain_allowlist_topN` (currently 10000)
- `detection.score_threshold` (currently 0.83)
- `detection.min_event_count` (currently 100)
- `detection.feature_weights` (per-feature weights for the composite score)
- `output.destination` and `output.alert_volume_cap`

## Failure Modes

- **Data degradation.** If `dns.queries` goes silent or starts being sampled, the analytic will silently produce zero or undercounted alerts. Mitigation: a smoke check at the start of the pipeline asserts a minimum row count for the prior day and fails loudly if the count is below an expected floor.
- **Population drift.** If a new corporate subnet starts using a fifth resolver, those hosts disappear from the analytic until the resolver list is updated. Mitigation: weekly review of the resolver list against network architecture.
- **Adversary adaptation.** An attacker who keeps query volume low and uses one of the top 10,000 parent domains as their C2 host (e.g., abuse of a legitimate dynamic DNS service) will evade this detection. This is a known limitation, captured in the analytic profile.
- **Benign drift.** New legitimate services that produce high-entropy subdomains and high volume will start tripping the analytic. The most likely culprits are new CDN vendors and new DLP or telemetry tools that encode data in DNS. Mitigation: the parent-domain allowlist is rebuilt weekly from organization-wide query volume.
- **Performance.** Pipeline runtime at current volume is roughly 12 minutes. The breaking point is unknown but is unlikely to be hit at less than about 4x current daily volume. Revisit if query volume grows substantially.

## Assumptions

- The four corporate resolvers continue to handle the bulk of internal DNS. If significant DNS over HTTPS adoption happens, coverage drops.
- `dns.queries` remains complete and on-schema. Tracked in the data source inventory.
- The CMDB host owner field is populated for at least 90% of in-scope hosts. Currently around 94%.
- Analysts will record triage outcomes on at least 80% of alerts so Phase 04 has data to work with. Verbal commitment from the SOC manager.
- Daily alert volume stays at or below 50. Above that, the consumer's noise tolerance is exceeded and the analytic effectively fails.

## Open Questions

- Whether to add a low-volume slow-beacon detector as a sibling analytic or fold it into this one. Leaning toward a sibling so the two can be tuned independently.
- Whether to surface the per-feature contributions in the alert payload or only the composite score plus the raw values. Current plan is raw values only, on the theory that analysts trust evidence more than they trust derived weights.

## Change Log

| Date | Author | Change |
|------|--------|--------|
| 2026-04-04 | Example Author | Initial draft |
| 2026-04-06 | Example Author | Lowered `score_threshold` from 0.85 to 0.83 after sample review during validation |
| 2026-04-07 | Example Author | Added rarity gate (top 10,000 parent domains) after observing CDN traffic dominating early output |

---

**Next step:** Validation against historical data per `validation_plan.md`, then write the analytic profile.
