# Method Justification

> One method justification per use case proposal. This is the formal record of running the Complexity Gate for a specific use case. It is the output of Phase 02 and the input to Phase 03. Future maintainers will read this document to understand why the analytic is built the way it is - write it accordingly.

## Summary

| Field | Value |
|-------|-------|
| **Use Case** | _Reference the corresponding `use_case_proposal.md`_ |
| **Author** | _Who ran the gate_ |
| **Date** | _YYYY-MM-DD_ |
| **Selected Tier / Step** | _Tier 1, or Tier 2 Step 1 / 2 / 3 / 4_ |
| **Status** | _Draft / In Review / Approved / Rejected_ |

## Gate Question

> Can you fully specify the detection logic without looking at historical data?

| Answer | Reasoning |
|--------|-----------|
| _Yes / No_ | _Why. If yes, the detection should be Tier 1. If no, explain what about the behavior makes it data-dependent - e.g., "we need to know what's normal for this host before we can call something abnormal."_ |

If the answer is **Yes**, fill out the **Tier 1** section below and skip the ladder. If **No**, fill out the ladder walkthrough.

---

## Tier 1: Deterministic Detection

_Only fill this section if you answered Yes to the gate question._

| Field | Value |
|-------|-------|
| **Detection Logic** | _The rule, query, or pseudocode that defines the detection_ |
| **Why This Is Sufficient** | _Why no learning is needed_ |
| **Discovery Origin** | _Was this rule informed by a prior data-science effort? If so, reference it. If not, say so._ |
| **Owner** | _Where this rule lives going forward (detection engineering, SIEM content team, etc.)_ |

If Tier 1, you are done with Phase 02. The rule belongs in your detection-engineering pipeline. Skip to **Approval**.

---

## Tier 2: Ladder Walkthrough

_Fill out one row per step you considered, in order. You must start at Step 1. Stop at the first step where the answer to "is this sufficient?" is yes._

### Step 1 - Counting & Frequency

| Field | Value |
|-------|-------|
| **Considered?** | Yes (always - this is the entry point) |
| **What it would look like for this use case** | _Describe the simplest counting / rarity / stack-ranking approach for this problem_ |
| **Sufficient?** | _Yes / No_ |
| **If no, what specifically fails?** | _Be concrete. "At threshold X we get Y false positives because Z." Not "it doesn't work well."_ |

### Step 2 - Statistical Baselines

_Only fill out if Step 1 was insufficient._

| Field | Value |
|-------|-------|
| **What it would look like for this use case** | _Which baseline, on which feature, with what threshold approach_ |
| **Sufficient?** | _Yes / No_ |
| **If no, what specifically fails?** | _Concrete failure mode of single-feature baselines for this behavior_ |

### Step 3 - Multi-Dimensional Anomaly Detection

_Only fill out if Step 2 was insufficient._

| Field | Value |
|-------|-------|
| **What it would look like for this use case** | _Which method, which features, what the output represents_ |
| **Sufficient?** | _Yes / No_ |
| **If no, what specifically fails?** | _Why unsupervised multi-dimensional methods can't get there_ |
| **Explainability plan** | _How an analyst will know **why** something was flagged. If you can't answer this, you're not ready for this step._ |

### Step 4 - Supervised Models

_Only fill out if Step 3 was insufficient. Requires the strongest justification._

| Field | Value |
|-------|-------|
| **What it would look like for this use case** | _Which model class, on which features, trained on what labels_ |
| **Source of labels** | _Where the labels come from. Must be from your environment, not synthetic or borrowed._ |
| **Evidence supervised beats unsupervised** | _What experiment shows supervised is actually better. Without this, do not escalate._ |
| **Operational requirements** | _Training pipeline, evaluation pipeline, drift monitoring, retraining cadence, explainability mechanism. All of these must be in place to deploy a Step 4 method._ |

---

## Selected Method

| Field | Value |
|-------|-------|
| **Tier / Step** | _The final selection_ |
| **Method Description** | _One paragraph: what the method is, what it consumes, what it produces_ |
| **Required Data Sources** | _Reference the Phase 01 data source inventory_ |
| **Required Features** | _Reference the Phase 01 feature catalog where possible. Note any new features that need to be engineered._ |
| **Output Format** | _Score? Ranked list? Per-host alert? Population summary? Match the output sketch from the use case proposal._ |
| **Tunable Parameters** | _What knobs the analytic exposes for tuning in Phase 04_ |

## Risks and Assumptions

_What you are betting on. These carry forward into Phase 03 (build) and Phase 04 (evaluate). If any of these stop being true, the analytic stops working._

- _Data assumption: ..._
- _Population assumption: ..._
- _Threshold assumption: ..._
- _Operational assumption: ..._

## Why Anything Simpler Wouldn't Work

_One or two sentences that an outside reader could use to understand the complexity choice. If you can't write this clearly, you haven't earned the complexity yet - go back down the ladder._

## Approval

| Field | Value |
|-------|-------|
| **Reviewer** | _Name / role of person who approved (must be someone other than the author)_ |
| **Date Approved** | _YYYY-MM-DD_ |
| **Conditions** | _Any conditions attached to approval (e.g., "approved for prototype only," "approved pending data quality validation")_ |
| **Decision** | _Approved / Rejected / Returned for revision_ |

---

**Next step:** If approved, this use case proceeds to Phase 03 for build.
