# Tuning Log - Worked Example

> Tuning log for `dns_tunneling_v1`. Entries begin during Phase 03 validation and continue through production. This log continues the DNS tunneling thread from Phases 02 and 03.

## Header

| Field | Value |
|-------|-------|
| **Analytic Name** | `dns_tunneling_v1` |
| **Owner** | Example Author, Data Science |
| **Created** | 2026-04-05 (seed entries from Phase 03 validation) |
| **Last Updated** | 2026-07-15 |

## Log

### Phase 03 - Validation Tuning (pre-production)

These entries are carried forward from the validation plan. They document the tuning decisions made before any analyst saw an alert.

| Date | Author | Change | Reason | Source | Impact |
|------|--------|--------|--------|--------|--------|
| 2026-04-05 | Example Author | Set initial `score_threshold` to 0.85 | Conservative starting point based on score distribution during validation | Validation analysis | Baseline. No prior comparison. |
| 2026-04-06 | Example Author | Lowered `score_threshold` from 0.85 to 0.83 | Sample review showed several real-looking suspicious cases in the 0.83 to 0.85 range were being dropped | Validation sample review | Recovered 4 alerts in the validation window that reviewers agreed were worth triaging |
| 2026-04-07 | Example Author | Added rarity gate: top 10,000 parent domains excluded | Validation output was dominated by CDN and ad-tech traffic. Known-good high-volume domains were drowning the signal. | Validation noise profile | Dropped ~60% of validation-period alerts without losing either of the two historical incidents |
| 2026-04-07 | Example Author | Allowlisted internal DLP agent parent domain (`dlp-telemetry.internal-vendor.example.com`) | DLP agent encodes host identifiers in DNS subdomains. High entropy and volume, completely benign. Identified during noise profile review. | Validation noise profile | Eliminated ~5 alerts/day in the validation replay |
| 2026-04-07 | Example Author | Allowlisted threat intel telemetry tool parent domain (`ti-collector.vendor-example.net`) | Threat intel agent produces high-cardinality DNS lookups as part of normal operation. Identified during noise profile review. | Validation noise profile | Eliminated ~3 alerts/day in the validation replay |

### Phase 04 - Production Tuning

| Date | Author | Change | Reason | Source | Impact |
|------|--------|--------|--------|--------|--------|
| 2026-04-22 | Example Author | Allowlisted new CDN vendor parent domain (`cdn-edge.newvendor-example.com`) | Analyst B reported expected benign. New CDN onboarded by the web team the prior week. High subdomain cardinality is by design for their content delivery. | Analyst feedback (alert `dns-tun-20260419-lindev0917-cdnvendor`) | Reduced daily volume by ~2 alerts/day |
| 2026-05-01 | Example Author | Added suppression rule for internal asset management tool DNS pattern (TXT record lookups matching `^asset-inv-[a-f0-9]{32}\.mgmt\.corp\.local$`) | Analyst A flagged this pattern three times. Internal tool encodes hardware inventory checksums in DNS TXT lookups. Confirmed with IT operations. | Analyst feedback (3 separate reports) | Eliminated a recurring false positive, approximately 3 per week |
| 2026-05-12 | Example Author | Allowlisted corporate telemetry agent parent domain (`telemetry-agent.corp-tools-example.com`) | New telemetry agent deployed during the monthly software push. Spike of 31 alerts on this day, all from the same parent domain. Confirmed benign with endpoint engineering. | Ad-hoc investigation of volume spike | Resolved the single-day spike. Ongoing reduction of ~1 alert/day |
| 2026-05-28 | Example Author | Allowlisted cloud backup vendor parent domain (`backup-svc.cloud-backup-example.com`) | Cloud backup agent encodes file checksums in subdomain strings. Two separate analyst reports over two weeks. Confirmed with IT operations. | Analyst feedback (2 reports) | Reduced expected benign alerts by ~1/day |
| 2026-06-15 | Example Author | Lowered `score_threshold` from 0.83 to 0.78 | After three months of allowlist growth and suppression rules, the false positive floor had dropped enough to safely lower the threshold. Manual review of alerts in the 0.78 to 0.83 range showed 4 cases in the prior month that were worth triaging but had been missed. | Scorecard prep and manual sample review | Caught 4 additional TP-class alerts in the following month. Volume increase was modest, approximately 1.5 alerts/day. Net positive. |
| 2026-07-02 | Example Author | Added `enrichment.host_recent_process` field to alert output | 38 "needs context" feedback entries in Q2 almost all traced back to analysts not knowing what software was running on the alerting host. Added the top-5 recent process names from EDR as an enrichment field. | Analyst feedback pattern identified during scorecard review | Pending next review. Expectation is that "needs context" rate drops and triage time decreases for ambiguous alerts. |

---

**Next step:** Reference specific entries from this log in the performance scorecard and the decision review. When someone asks "why is the threshold 0.78?" the answer is the 2026-06-15 entry.
