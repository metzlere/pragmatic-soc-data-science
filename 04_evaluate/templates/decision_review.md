# Decision Review

> One decision review per analytic, per review cadence (e.g., monthly or quarterly). This is the formal record of a periodic keep/kill decision for a production analytic. Future maintainers will read this document to understand why an analytic was retained, revised, narrowed, or retired - and to hold the decision accountable at the next review. Write it accordingly.

## Summary

| Field | Value |
|-------|-------|
| **Analytic Name** | _The analytic under review_ |
| **Reviewer** | _Who ran the review_ |
| **Date** | _YYYY-MM-DD_ |
| **Review Period** | _Window of operational data the review covers - e.g., 2026-01-01 to 2026-03-31_ |
| **Prior Decision** | _Result of the most recent prior review (Keep / Tune / Reduce role / Replace / Kill / N/A first review)_ |
| **This Decision** | _Keep / Tune / Reduce role / Replace / Kill_ |

## Context from prior phases

| Field | Value |
|-------|-------|
| **Method Justification** | _Path to the corresponding `method_justification.md` from Phase 02_ |
| **Selected Tier / Step** | _As recorded in the method justification_ |
| **What "working" was supposed to look like** | _Quote the user's Phase 02 answer to "how will you know this is working in production?"_ |
| **Stated kill criteria** | _Quote the user's Phase 02 answer to "what would cause you to kill it?"_ |
| **Watch items from prior phases** | _Anything flagged in notes blocks of upstream artifacts_ |

## Operational evidence

_Pull from the `performance_scorecard.md`, `tuning_log.md`, and analyst feedback over the review period._

| Field | Value |
|-------|-------|
| **Alert volume (period)** | _Total alerts produced in the window. Compare to expectations._ |
| **Outcome distribution** | _True positive / false positive / expected benign / needs context / inconclusive - counts and percentages_ |
| **Analyst burden** | _Estimated time spent triaging alerts from this analytic in the period_ |
| **Tuning actions taken** | _What was changed during the period and why. Reference `tuning_log.md`._ |
| **Drift / health indicators** | _Anything from analytic health monitoring - data quality changes, dependency breakage, environmental drift_ |
| **Operational value observed** | _Concrete examples of the analytic surfacing meaningful behavior, or concrete examples of it failing to_ |

## Verdict against the original contract

For each item, state explicitly whether the operational evidence above meets the expectation set in Phase 02.

| Item | Expected (from Phase 02) | Observed | Met? |
|------|--------------------------|----------|------|
| _e.g., Alert volume_ | _e.g., ~5/day_ | _e.g., ~30/day_ | _Yes / No / Partial_ |
| _e.g., True positive rate_ | _e.g., > 50%_ | _e.g., 12%_ | _Yes / No / Partial_ |
| _Add a row per measurable expectation_ | | | |

If any of the **stated kill criteria** from Phase 02 are now true, state that here explicitly. Do not soften it.

## Decision

| Field | Value |
|-------|-------|
| **Decision** | _Keep / Tune / Reduce role / Replace with simpler method / Kill_ |
| **Rationale** | _One paragraph. Tied to the verdict table above, not to vibes._ |
| **If Tune:** what changes | _Specific threshold / suppression / retraining changes. Reference `tuning_log.md` for record-keeping._ |
| **If Reduce role:** new role | _Hunt input? Enrichment? Contextual scoring? - anything other than direct alerting._ |
| **If Replace:** what replaces it | _The simpler method, and why it was not the original choice._ |
| **If Kill:** sunset plan | _Reference `sunset_protocol.md`. Date the analytic stops running. Where its prior outputs / artifacts are archived._ |
| **Next review date** | _When this decision is revisited. Required even for Keep._ |

## Approval

| Field | Value |
|-------|-------|
| **Approver** | _Name / role of person approving the decision (must be someone other than the reviewer)_ |
| **Date Approved** | _YYYY-MM-DD_ |
| **Conditions** | _Any conditions attached to approval_ |

---

**Next step:** File this review with the analytic's documentation. If the decision is Kill, follow `sunset_protocol.md`. If the decision is Keep or Tune, schedule the next review.
