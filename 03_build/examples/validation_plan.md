# Validation Plan - Worked Example

> Validation plan for `dns_tunneling_v1`. Continues the DNS tunneling thread from Phase 02 and the design doc example. The point of this artifact is to prove that the analytic does what the design doc says it does, before any analyst sees an alert.

## Header

| Field | Value |
|-------|-------|
| **Analytic Name** | `dns_tunneling_v1` |
| **Author** | Example Author, Data Science |
| **Date** | 2026-04-07 |
| **Status** | Passed |

## What Counts as "Validated"

For this analytic to be considered shippable, all of the following must be true:

- The pipeline runs end to end on 30 days of historical `dns.queries` data without errors.
- The analytic flags at least one of the two known historical DNS tunneling incidents from 2025 (IR-2025-014 and IR-2025-027).
- A manual review of 30 sample alerts confirms that the score and the evidence fields are consistent with the design doc, and that the alerts are at least plausibly worth a triage decision.
- Daily alert volume on a normal week is at or below 25, comfortably under the 50/day cap from the use case proposal.
- The pivot query in the alert payload returns the expected raw DNS rows when run against the SIEM.

## Test Data

| Dataset | Source | Time Window | What It Is |
|---------|--------|-------------|------------|
| Historical replay | `dns.queries` | 2025-11-01 to 2025-11-30 | Normal production data with one known incident embedded (IR-2025-014) |
| Historical replay | `dns.queries` | 2025-09-15 to 2025-09-22 | Window covering IR-2025-027 |
| Synthetic | Hand-built CSV | n/a | A small set of fabricated rows that exercises high-entropy, high-volume, NXDOMAIN-heavy patterns and a clean baseline case |

The DNS data is internal but not export-restricted. No special handling beyond standard data lake access controls.

## Checks

### Logic Checks

- [x] `subdomain_entropy` matches a hand-calculated Shannon entropy on five spot-checked subdomain strings.
- [x] `nxdomain_ratio` matches a manually computed ratio on a sample window.
- [x] `host_baseline_p99` for a chosen `(host, parent_domain)` pair matches the value computed manually with `numpy.percentile`.
- [x] Population filter excludes the lab subnet `10.99.0.0/16`. Verified by running on a window where lab traffic is known to be present and confirming zero alerts on lab hosts.
- [x] Rarity gate drops the top 10,000 parent domains. Spot-checked against the daily allowlist file.
- [x] Composite score is reproducible: running the pipeline twice on the same input produces identical scores.

### Output Checks

- [x] Every required field listed in the design doc's output schema is present and populated on every alert in the validation run.
- [x] The `pivot_query` field contains a string that, when pasted into the SIEM, returns rows for the alerted `(host, parent_domain)` pair within the alerted time window. Tested on 10 sample alerts.
- [x] `enrichment.host_owner_team` is populated for at least 90% of alerts. Observed: 94%.
- [x] `enrichment.parent_domain_age_days` is populated for at least 70% of alerts. Observed: 81%. The remainder are domains with no passive DNS history available.

### Historical Recall

- [x] Alerts on incident IR-2025-014 (host `WIN-FIN-2841`, parent domain `unusual-domain-example.net`) when run against the November 2025 replay window. Score: 0.91.
- [x] Alerts on incident IR-2025-027 (host `LIN-DEV-0412`, parent domain `another-example.org`) when run against the September 2025 window. Score: 0.87.

Both historical incidents are caught. There are no other known historical DNS tunneling incidents to test against in our retention window.

### Noise Profile

- [x] Sampled 50 alerts from a normal-week run (2025-11-10 to 2025-11-16).
- [x] Categorized: 18 plausibly suspicious (would warrant a triage decision), 24 benign-but-rare (mostly new CDN and telemetry vendors), 6 broken (parent domain was malformed in the source data), 2 unknown.
- [x] Identified the top false positive sources: a new internal DLP agent that encodes hostnames in DNS subdomains, and a third-party threat intel telemetry tool. Both added to the parent-domain allowlist.
- [x] After the allowlist additions, daily volume on the same week dropped from an average of 32 to an average of 9 alerts per day.

### Failure Mode Checks

- [x] Pipeline raises a clear error and exits non-zero when `dns.queries` returns fewer than the minimum expected daily row count. Tested by pointing the pipeline at an empty test table.
- [x] Pipeline tolerates a missing CMDB lookup row by leaving `host_owner_team` null and continuing. Tested by removing a known host from a copy of the CMDB lookup table.
- [x] Pipeline runtime on a full day of production data is 12 minutes 41 seconds, well under the 30-minute soft target.
- [x] Pipeline does not crash on the synthetic edge case where every query in the window is NXDOMAIN.

## Tuning Notes

| Date | Change | Reason |
|------|--------|--------|
| 2026-04-05 | Set initial `score_threshold` to 0.85 | Conservative starting point based on the score distribution histogram |
| 2026-04-06 | Lowered `score_threshold` from 0.85 to 0.83 | Sample review showed that several real-looking suspicious cases sat in the 0.83 to 0.85 range and were being dropped |
| 2026-04-07 | Added rarity gate (top 10,000 parent domains) | Validation output was dominated by CDN and ad-tech traffic. The rarity gate drops it without losing any of the two historical incidents |
| 2026-04-07 | Allowlisted internal DLP agent and threat intel telemetry parent domains | Identified during the noise profile review |

These entries are the seed for the Phase 04 tuning log. They will be carried forward when the analytic ships.

## Findings and Limitations

- Cannot validate against IR-2025-001 (the earliest known DNS tunneling incident) because the DNS logs from that window have been rolled out of retention. The Phase 01 inventory already flags `dns.queries` as 90 days hot.
- Volume is acceptable on weekdays. The Sunday 02:00 UTC corporate software update window produces a brief spike that is currently within tolerance but should be revisited if it grows.
- The two historical incidents both involve sustained, high-volume tunneling. The analytic has not been validated against slow-beacon-style tunneling because no known historical incidents of that shape exist in our retention window. This is captured as a known blind spot in the analytic profile.

## Sign-off

| Role | Name | Date |
|------|------|------|
| **Author** | Example Author, Data Science | 2026-04-07 |
| **Reviewer (peer)** | Peer Data Scientist | 2026-04-07 |
| **Consumer / Stakeholder** | Tier 2 Triage Lead | 2026-04-08 |

---

**Next step:** Profile is written, analytic ships to the Tier 2 queue on 2026-04-15. Phase 04 tracking begins on the same day.
