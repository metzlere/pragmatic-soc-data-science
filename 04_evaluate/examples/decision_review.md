# Decision Review - Worked Example

> First quarterly decision review for `dns_tunneling_v1`. This continues the DNS tunneling thread from Phases 02, 03, and the performance scorecard. The review covers the first full quarter of production operation.

## Summary

| Field | Value |
|-------|-------|
| **Analytic Name** | `dns_tunneling_v1` |
| **Reviewer** | Example Author, Data Science |
| **Date** | 2026-07-20 |
| **Review Period** | 2026-04-15 to 2026-07-15 |
| **Prior Decision** | N/A (first review) |
| **This Decision** | Keep |

## Context from prior phases

| Field | Value |
|-------|-------|
| **Method Justification** | `02_select/examples/method_justification.md` |
| **Selected Tier / Step** | Tier 2, Step 2 (Statistical Baselines) with a Step 1 rarity component |
| **What "working" was supposed to look like** | "Under 25 alerts per day, with at least half of reviewed alerts being either truly suspicious or correctly identifying real behavior worth a triage decision." |
| **Stated kill criteria** | "Kill if the analytic produces more than 50 alerts/day sustained for two weeks after tuning, or if the true positive rate on reviewed alerts stays below 5% for a full quarter." |
| **Watch items from prior phases** | DNS-over-HTTPS adoption could erode coverage. CMDB host owner coverage is a dependency. Analyst feedback rate needs to stay above 70% for scorecard data to be meaningful. |

## Operational evidence

| Field | Value |
|-------|-------|
| **Alert volume (period)** | 782 total, averaging 8.6/day. Well under the 25/day target. Peak was 31 on a single day (telemetry agent deployment, resolved via allowlist). |
| **Outcome distribution** | TP: 47 (9.3% of reviewed), FP: 89 (17.5%), Expected benign: 312 (61.4%), Needs context: 38 (7.5%), Inconclusive: 22 (4.3%). 274 alerts unreviewed (35% of total). |
| **Analyst burden** | ~63 hours total triage time. Average 7.4 min/alert. 52 alerts required extended investigation (>15 min), 47 of which were true positives. |
| **Tuning actions taken** | 7 changes in 91 days: 4 allowlist additions, 1 suppression rule, 1 threshold reduction (0.83 to 0.78), 1 enrichment field addition. All documented in the tuning log. |
| **Drift / health indicators** | Data source stable. CMDB host owner coverage drifted from 94% to 89% due to infrastructure refresh. No DNS-over-HTTPS adoption detected. Passive DNS and ASN enrichment healthy. |
| **Operational value observed** | Two true positives escalated to incident response and confirmed as actual compromise (IR-2026-041, IR-2026-044). One additional true positive led to the discovery of an unauthorized dynamic DNS service running on an engineering workstation. |

## Verdict against the original contract

| Item | Expected (from Phase 02) | Observed | Met? |
|------|--------------------------|----------|------|
| Alert volume | ≤25/day | 8.6/day avg | Yes |
| True positive rate (reviewed) | ≥5% | 9.3% | Yes |
| Detection accuracy (TP + expected benign) | ≥50% of reviewed | 70.7% | Yes |
| Analyst feedback rate | ≥70% | 65% | No |
| CMDB host owner coverage | ≥90% | 89% | No (marginal) |
| Sustained volume breach (>50/day for 2 weeks) | Must not occur | Did not occur | Yes |

Neither of the stated kill criteria from Phase 02 are met. The TP rate of 9.3% is above the 5% floor. Alert volume never sustained above 50/day.

Two items are below expectations but neither represents a failure of the analytic itself. The feedback rate is a staffing issue on the watch floor. The CMDB coverage is an infrastructure data quality issue. Both have been flagged to the relevant teams.

## Decision

| Field | Value |
|-------|-------|
| **Decision** | Keep |
| **Rationale** | The analytic is performing within its original contract on every metric that the data science team controls. It has surfaced two confirmed compromises in its first quarter. Alert volume is well under the cap. The true positive rate exceeds the kill threshold. The primary noise source (expected benign from legitimate high-entropy DNS services) is being systematically addressed through allowlist growth and should stabilize. The two below-target metrics (feedback rate and CMDB coverage) are external dependencies, not analytic failures. |
| **If Tune: what changes** | Continue allowlist growth as new benign patterns are identified. Monitor the impact of the 2026-07-02 enrichment field addition on "needs context" rates. Revisit whether the rarity gate threshold (top 10,000 parent domains) should be adjusted based on the next quarter's data. |
| **Next review date** | 2026-10-15 |

## Approval

| Field | Value |
|-------|-------|
| **Approver** | SOC Detection Engineering Lead |
| **Date Approved** | 2026-07-22 |
| **Conditions** | If the analyst feedback rate has not improved to at least 70% by the next review, the team should explore automated feedback collection or reduce the number of alerts routed to the overnight shift. |

---

**Next step:** File this review with the `dns_tunneling_v1` documentation. Schedule the next review for 2026-10-15. Continue tuning per the scorecard recommendations.
