# Performance Scorecard - Worked Example

> First quarterly scorecard for `dns_tunneling_v1`. The analytic went live on 2026-04-15. This scorecard covers the first full quarter of production operation. It continues the DNS tunneling thread from Phases 02 and 03.

## Header

| Field | Value |
|-------|-------|
| **Analytic Name** | `dns_tunneling_v1` |
| **Owner** | Example Author, Data Science |
| **Review Period** | 2026-04-15 to 2026-07-15 |
| **Reviewer** | Example Author |
| **Date** | 2026-07-18 |
| **Prior Scorecard** | N/A (first review) |

## Alert Volume

| Metric | This Period | Prior Period | Expected |
|--------|-------------|--------------|----------|
| Total alerts | 782 | N/A | ~675 (based on ~25/day target from validation, adjusted for 91-day window) |
| Alerts per day (avg) | 8.6 | N/A | ≤25 |
| Alerts per day (peak) | 31 | N/A | ≤50 |

Volume is well within the cap from the use case proposal. The peak of 31 occurred on 2026-05-12 during a corporate software deployment that temporarily introduced a new telemetry agent with high-entropy DNS patterns. That was a one-day spike and resolved after the agent was allowlisted.

## Outcome Distribution

| Outcome | Count | Percent |
|---------|-------|---------|
| True positive | 47 | 6.0% |
| False positive | 89 | 11.4% |
| Expected benign | 312 | 39.9% |
| Needs context | 38 | 4.9% |
| Inconclusive | 22 | 2.8% |
| **Unreviewed** | 274 | 35.0% |

The expected benign rate is the biggest number here. Most of these are legitimate services that encode data in DNS subdomains. The analytic is detecting real behavior, but in many cases that behavior is not malicious. The allowlist has grown from 3 entries at ship to 14 entries now. Each addition was driven by analyst feedback and logged in the tuning log.

The unreviewed rate of 35% is too high. The primary cause is that the Tier 2 queue has been short-staffed for the last six weeks. Alerts that arrived during overnight shifts were less likely to be reviewed. This is an operational problem, not an analytic problem, but it limits our ability to assess signal quality with confidence.

### Feedback coverage

| Metric | Value |
|--------|-------|
| Total alerts in period | 782 |
| Alerts with analyst feedback | 508 |
| Feedback rate | 65% |

Below the 80% target. See note above on staffing. The SOC manager is aware and plans to address the overnight coverage gap in Q3.

## Analyst Burden

| Metric | Value |
|--------|-------|
| Estimated total triage time (hours) | ~63 |
| Average time per alert (minutes) | 7.4 |
| Alerts requiring extended investigation (>15 min) | 52 |

Average triage time is reasonable. The 52 extended investigations break down as: 47 true positives (which are expected to take longer) and 5 "needs context" alerts where the analyst had to go find additional information before making a call. The "needs context" cases are mostly hosts where the CMDB owner field was blank, which forced the analyst to track down the host owner manually.

## Actionability

| Metric | Value |
|--------|-------|
| Alerts marked "actionable" | 441 |
| Alerts marked "not actionable" | 67 |
| Actionability rate | 87% (of reviewed alerts) |
| Most common reason for "not actionable" | Missing host owner context from CMDB |

The 13% of alerts marked not actionable almost all trace back to gaps in the CMDB host owner field. The analytic profile already lists CMDB coverage as a dependency. The current CMDB population rate for in-scope hosts has drifted from 94% at ship time to 89% due to a wave of new hosts from the infrastructure refresh. Flagged to the CMDB team.

## Signal Quality Trend

| Period | TP Rate | FP Rate | Alerts/Day (avg) | Actionability |
|--------|---------|---------|-------------------|---------------|
| Q2 2026 (partial, first quarter) | 9.3% | 17.5% | 8.6 | 87% |

First scorecard, so no trend yet. These numbers become the baseline. The TP rate of 9.3% is computed against reviewed alerts only (47 TP out of 508 reviewed). If we count expected benign as "correctly detected but not malicious," the detection accuracy rate is 70.7% (the analytic correctly identified real behavior in 359 out of 508 reviewed cases). The distinction matters because expected benign is not the same as a false positive. The analytic worked. The behavior just was not malicious.

## Tuning Actions This Period

| Date | Change | Impact |
|------|--------|--------|
| 2026-04-22 | Allowlisted new CDN vendor parent domain | Reduced daily volume by ~2 alerts/day |
| 2026-05-01 | Suppressed internal asset management tool DNS pattern | Eliminated a recurring false positive (~3/week) |
| 2026-05-12 | Allowlisted corporate telemetry agent parent domain | Resolved the single-day spike of 31 alerts |
| 2026-05-28 | Allowlisted cloud backup vendor parent domain | Reduced expected benign alerts by ~1/day |
| 2026-06-15 | Lowered score_threshold from 0.83 to 0.78 | Caught 4 additional TP-class alerts in the following month that would have been missed at 0.83. Volume increase was modest (~1.5 alerts/day). Net positive. |

Five tuning actions in 91 days is reasonable for a new analytic. The allowlist additions are expected to taper off as the common benign patterns get captured. Full details in the tuning log.

## Drift and Health Indicators

- **Data source health:** `dns.queries` has been stable. No schema changes, no sampling, no gaps. One brief outage on 2026-06-03 (resolver maintenance, ~2 hours of missing data). The pipeline's minimum row count check caught it and logged a warning. No alerts were missed because the maintenance window fell during a low-traffic period.
- **Population changes:** The infrastructure refresh added approximately 400 new hosts to the corporate network. These hosts are covered by the analytic but roughly 40% of them are missing CMDB owner data. This is the primary driver of the CMDB coverage drop from 94% to 89%.
- **Dependency health:** Passive DNS enrichment and ASN lookups are stable. CMDB coverage is degraded (see above).
- **Environmental changes:** No new DNS-over-HTTPS adoption detected. The four corporate resolvers are still handling the bulk of internal DNS. The assumption from the design doc holds for now.

## Summary Assessment

The analytic is performing within expectations for a first quarter. Alert volume is well under the cap, and the true positive rate on reviewed alerts is modest but meaningful. The 47 true positives in 91 days include two incidents that were escalated to the incident response team, both of which were confirmed as actual compromise. The biggest operational issue is the 35% unreviewed rate, which is a staffing problem on the watch floor, not an analytic problem. The biggest analytic issue is the high expected benign rate, which is being addressed through allowlist growth and should stabilize as the common benign patterns are captured. Recommendation for the decision review: Keep, with continued tuning focus on reducing the expected benign rate and improving CMDB coverage for the new host population.

---

**Next step:** This scorecard feeds the Q2 2026 decision review for `dns_tunneling_v1`.
