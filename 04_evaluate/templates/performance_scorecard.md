# Performance Scorecard

> One scorecard per analytic, updated on a regular cadence (monthly or quarterly). This is the artifact that tells you whether your analytic is earning its keep. It tracks signal quality, analyst burden, actionability, and drift indicators over time. The decision review pulls from this document, so keep it honest and keep it current.
>
> The first scorecard you fill out will take some effort. After that, most of it is updating the numbers and noting what changed. If you automate the data collection, even better. But even a manually updated scorecard is better than no scorecard at all.

## Header

| Field | Value |
|-------|-------|
| **Analytic Name** | _Match the design doc_ |
| **Owner** | _Team or person responsible_ |
| **Review Period** | _e.g., 2026-01-01 to 2026-03-31_ |
| **Reviewer** | _Who compiled this scorecard_ |
| **Date** | _YYYY-MM-DD_ |
| **Prior Scorecard** | _Link or date of the previous scorecard, or "N/A first review"_ |

## Alert Volume

_How much output is this analytic producing? Compare to what was expected in the use case proposal and to the prior period._

| Metric | This Period | Prior Period | Expected |
|--------|-------------|--------------|----------|
| Total alerts | | | |
| Alerts per day (avg) | | | |
| Alerts per day (peak) | | | |

If volume changed significantly, note why. New data sources, tuning changes, environmental shifts, or something else.

## Outcome Distribution

_Pull from analyst feedback records. If analysts are not recording feedback on enough alerts to make this meaningful, that is the first problem to solve._

| Outcome | Count | Percent |
|---------|-------|---------|
| True positive | | |
| False positive | | |
| Expected benign | | |
| Needs context | | |
| Inconclusive | | |
| **Unreviewed** | | |

The unreviewed count matters. If a large share of alerts are going unreviewed, either volume is too high, the routing is wrong, or analysts have stopped trusting the output. All three are problems.

### Feedback coverage

| Metric | Value |
|--------|-------|
| Total alerts in period | |
| Alerts with analyst feedback | |
| Feedback rate | |

If feedback coverage is below an acceptable threshold (you decide what that is, but somewhere around 70-80% is a reasonable starting point), note what is preventing it and what the plan is to improve it.

## Analyst Burden

_How much time are analysts spending on this analytic's output?_

| Metric | Value |
|--------|-------|
| Estimated total triage time (hours) | |
| Average time per alert (minutes) | |
| Alerts requiring extended investigation (>15 min) | |

If you are not tracking time per alert, estimate it. Even rough estimates are useful for spotting trends. If analyst burden is growing and signal quality is not improving alongside it, that is a warning sign.

## Actionability

_Are the alerts giving analysts enough to work with?_

| Metric | Value |
|--------|-------|
| Alerts marked "actionable" | |
| Alerts marked "not actionable" | |
| Actionability rate | |
| Most common reason for "not actionable" | |

If analysts are regularly saying the alert does not contain enough context to make a decision, that is a build problem, not an analyst problem. Go back to the output schema and figure out what is missing.

## Signal Quality Trend

_Track these numbers over time. A single scorecard is a snapshot. The trend is what tells you whether things are getting better or worse._

| Period | TP Rate | FP Rate | Alerts/Day (avg) | Actionability |
|--------|---------|---------|-------------------|---------------|
| _e.g., Q1 2026_ | | | | |
| _e.g., Q2 2026_ | | | | |
| _e.g., Q3 2026_ | | | | |

If this is the first scorecard, there is no trend yet. That is fine. The point is to start tracking so the next review has something to compare against.

## Tuning Actions This Period

_Summarize what was changed during this review period and whether it helped. Pull details from the tuning log._

| Date | Change | Impact |
|------|--------|--------|
| | | |

If nothing was tuned during the period, say so. If the scorecard shows noise problems and nothing was tuned, that is worth calling out explicitly.

## Drift and Health Indicators

_Is anything changing underneath the analytic that could affect its performance?_

- **Data source health:** _Any gaps, sampling changes, schema changes, or latency shifts in the input data?_
- **Population changes:** _New subnets, new user groups, infrastructure migrations, anything that changes the population the analytic sees?_
- **Dependency health:** _Are enrichment sources, lookup tables, and upstream pipelines still working as expected?_
- **Environmental changes:** _New tools deployed, new vendors onboarded, policy changes that change what "normal" looks like?_

If you have automated health monitoring, reference the dashboards or checks here. If you do not, this section is a manual review of whether the ground has shifted since the last scorecard.

## Summary Assessment

_One paragraph. What is the bottom line for this analytic right now? Is it earning its keep? Is it trending in the right direction? What is the single most important thing to address before the next review?_

---

**Next step:** This scorecard feeds the periodic decision review. If the numbers here do not support keeping the analytic running, say so.
