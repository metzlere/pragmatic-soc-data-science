# Validation Plan

> Phase 03 validation answers a narrower question than Phase 04 will: does this analytic actually do what the design doc says it does. You are not trying to prove the analytic is operationally valuable yet. That comes later. You are trying to prove that the logic is correct, the outputs are sane, and the obvious noise has been tuned out before any analyst sees an alert.
>
> Fill this in before you share with any consumer of the analytic. Update it as you find new things you want to check.

## Header

| Field | Value |
|-------|-------|
| **Analytic Name** | _Match the design doc_ |
| **Author** | _Who is doing the validation_ |
| **Date** | _YYYY-MM-DD_ |
| **Status** | _Planned / In Progress / Passed / Blocked_ |

## What Counts as "Validated"

_State the bar in plain language. Validation is not a single number. It is a set of checks you have decided are sufficient for shipping. Examples:_

- _The analytic produces output without errors on N days of historical data._
- _The analytic flags at least one of the historical incidents we know about._
- _Manual review of M sample alerts confirms the logic is doing what the design doc says._
- _Alert volume is under the consumer's noise tolerance after tuning._

_If you cannot articulate what "good enough to ship" means, you are not ready to validate yet. Go back to the design doc._

## Test Data

_What data are you running the analytic against, and why._

| Dataset | Source | Time Window | What It Is |
|---------|--------|-------------|------------|
| _e.g., historical replay_ | _`dns.queries`_ | _2025-Q4_ | _Normal production data with known incidents embedded_ |
| _e.g., red team logs_ | _Purple team archive_ | _2025-11-15 exercise_ | _Known-malicious traffic from a controlled test_ |
| _e.g., synthetic_ | _Generated_ | _N/A_ | _Hand-built data to exercise edge cases_ |

If you are working with sensitive data, note any handling restrictions here.

## Checks

_The actual things you are going to verify. Each check should be specific enough that somebody else could repeat it. A check that is just "looks reasonable" is not a check._

### Logic Checks

_The analytic does what the design doc says it does._

- [ ] _e.g., Detection threshold fires on the synthetic high-entropy case and not on the synthetic baseline case._
- [ ] _e.g., Population filter correctly excludes the lab subnets._

### Output Checks

_The output schema is correct and actionable._

- [ ] _e.g., Every required field in the design doc is present and populated on every alert._
- [ ] _e.g., Enrichment fields are populated for at least 95% of alerts._

### Historical Recall

_The analytic catches things you already know were bad._

- [ ] _e.g., Alerts on incident IR-2025-014 (DNS C2, host HOST-7788) when run against November logs._
- [ ] _e.g., Alerts on incident IR-2025-027._

If you do not have historical incidents to test against, say so. That is a real limitation and Phase 04 will need to compensate with closer monitoring early on.

### Noise Profile

_Look at the alerts the analytic produces on normal data. Sample them by hand. Categorize them. Tune the obvious problems out before shipping._

- [ ] _Sampled N alerts from normal-day data._
- [ ] _Categorized into: real / benign-but-rare / clearly broken / unknown._
- [ ] _Identified and addressed the top false positive sources._
- [ ] _Final volume is under the agreed threshold from the use case proposal._

### Failure Mode Checks

_Confirm the analytic fails the way you expect it to. Pull these from the Failure Modes section of the design doc._

- [ ] _e.g., Pipeline produces a clear error (not silent empty output) when `dns.queries` returns zero rows._
- [ ] _e.g., Pipeline handles a missing CMDB lookup without crashing._
- [ ] _e.g., Pipeline runtime stays under N minutes at expected daily volume._

## Tuning Notes

_What you adjusted during validation, and why. This becomes the seed for the Phase 04 tuning log. Do not skip writing it down. Six months from now you will not remember why the threshold is 0.83 and not 0.85._

| Date | Change | Reason |
|------|--------|--------|
| _YYYY-MM-DD_ | _Raised score threshold from 0.7 to 0.83_ | _Sample review showed everything below 0.83 was CDN traffic_ |

## Findings and Limitations

_Anything the validation surfaced that the team and the consumers should know about before the analytic ships._

- _e.g., Cannot validate against IR-2025-014 because the DNS logs from that window were rolled out of retention._
- _e.g., Volume is acceptable on weekdays but spikes during the monthly software update window. Plan to revisit._

## Sign-off

| Role | Name | Date |
|------|------|------|
| **Author** | | |
| **Reviewer (peer)** | | |
| **Consumer / Stakeholder** | | |

The reviewer should be somebody other than the author. The consumer should be somebody from the team that is going to receive the alerts. If you cannot get a consumer to look at the validation results before shipping, you have a Phase 04 problem waiting to happen.

---

**Next step:** Once validation passes, write the analytic profile and hand off to Phase 04.
