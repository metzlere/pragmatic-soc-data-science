# Use Case Proposal

> One use case proposal per candidate gap from Phase 01. The point of this artifact is to force precision before any method selection happens. If you can't fill these fields in clearly, the gap isn't ready for Phase 02 yet.

## Summary

| Field | Value |
|-------|-------|
| **Use Case Name** | _Short descriptive name (e.g., "DNS tunneling detection on internal recursive resolvers")_ |
| **Source Gap** | _Reference the Phase 01 candidate (gap name and ATT&CK ID)_ |
| **Author** | _Who proposed this_ |
| **Date** | _YYYY-MM-DD_ |
| **Status** | _Draft / In Review / Approved / Rejected_ |

## Problem Statement

_What specific behavior are you trying to detect? Describe it in plain language, in terms of what would be observable in the data - not in terms of the technique label. "Hosts performing DNS queries with high-entropy subdomains at sustained volume to a small number of parent domains" is a problem statement. "DNS tunneling" is not._

## Why This Matters

_One or two sentences on why this is worth detecting in your environment. Reference the threat model, prior incidents, leadership priorities, or whatever motivates the work._

## Consumer

| Field | Value |
|-------|-------|
| **Primary Consumer** | _Who receives the output? Triage analysts? Threat hunters? An enrichment pipeline? A specific named team?_ |
| **How They'll Use It** | _Investigate as alerts? Pivot during hunts? Use as enrichment context on other alerts? Feed a dashboard?_ |
| **Tolerance for Noise** | _High (hunters can sift) / Medium / Low (must be triage-ready)_ |

The consumer drives almost everything else - output format, signal-to-noise targets, latency requirements. Be specific about who this is for.

## Success Criteria

_What does "good enough" look like? Define this in terms an analyst would recognize. Examples:_

- _N true-positive investigations per month_
- _Replacement of an existing noisy rule with measurable noise reduction_
- _Coverage of a previously blind technique with at least one validated true positive in the first 90 days_
- _Reduction in mean-time-to-detect for a specific behavior class_

_Be honest. Don't write success criteria you can't measure. Don't write criteria so loose that anything counts as success._

## Scope

| Field | Value |
|-------|-------|
| **In Scope (Data)** | _Which data sources, which tables, which time windows_ |
| **In Scope (Population)** | _Which hosts, users, network segments, asset classes_ |
| **Out of Scope** | _What you are explicitly not trying to catch with this use case. This is as important as what's in scope._ |
| **Volume Constraints** | _Approximate input volume (events/day) and any filtering required to keep it tractable_ |

## Constraints

_Anything that limits how you can build this:_

- _Latency requirements (real-time? hourly batch? daily?)_
- _Retention windows on the underlying data_
- _Data sources you can't touch (PII, legal restrictions, vendor limitations)_
- _Populations you can't monitor (executive accounts, contractor segments, etc.)_
- _Compute or storage limits_

## Output Sketch

_Even at the proposal stage, sketch what an alert needs to carry to be actionable. Remember the lessons learned from the root README. An analytic output is only useful if the person receiving it has enough context to act on it. List the fields the output must contain, e.g.:_

- _Source host / user_
- _Time window of the suspicious behavior_
- _Score or severity_
- _Evidence: which feature(s) tripped, with values_
- _Enrichment: ASN, geo, process context, recent related activity_
- _A pivot link or query the analyst can run to dig deeper_

If you can't describe what an alert looks like, you can't describe what success looks like either.

## Assumptions

_What you are betting on being true. These become the things to monitor in Phase 04. If any of them stop being true, the analytic stops working._

- _e.g., "The data source remains complete and on-schema."_
- _e.g., "The population of in-scope hosts is stable enough that baselines are meaningful."_
- _e.g., "Analysts will provide feedback on alerts within a week of firing."_

## Open Questions

_Anything you don't yet have an answer to. Better to surface it here than to discover it mid-build._

---

**Next step:** If this proposal is approved, proceed to `method_justification.md` to walk the use case through the Complexity Gate.
