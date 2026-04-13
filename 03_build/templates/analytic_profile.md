# Analytic Profile

> One page. The artifact that travels outside the data science team. Adjacent teams, leadership, external groups. They are not going to read your code or your design doc. They will read this. If you cannot fit your analytic on one page, the analytic is doing too much or you do not understand it well enough yet.
>
> Write this last, after the analytic is built and validated. Use plain language. No model jargon. If you have to use a technical term, define it in the same sentence.

## Header

| Field | Value |
|-------|-------|
| **Analytic Name** | _Short, descriptive_ |
| **Owner** | _Team or person responsible_ |
| **Status** | _In validation / Live / Tuning / Sunset pending_ |
| **Last Updated** | _YYYY-MM-DD_ |
| **Version** | _e.g., v1.0_ |

## What This Detects

_One or two sentences. Plain language. No jargon. The reader should understand the threat or behavior in question without needing to know what an Isolation Forest is._

## How It Works

_Two or three sentences. The intuition, not the implementation. "We look at how often each host queries each external domain, and flag hosts whose query patterns look very different from everyone else's." That kind of thing. Save the algorithm names for the design doc._

## What an Alert Looks Like

_Show the actual fields. A table, a JSON sketch, or a screenshot. Whatever makes it concrete._

| Field | Example Value |
|-------|---------------|
| _e.g., host_ | _e.g., HOST-1234_ |
| _e.g., score_ | _e.g., 0.92_ |
| _e.g., evidence_ | _e.g., 14k DNS queries to one parent domain over 6 hours, 90% NXDOMAIN_ |


## Current Reliability

_Be honest. Where is this on the trust scale right now?_

- **Volume:** _Approximate alerts per day_
- **Precision so far:** _What you have observed in validation or early production_
- **Known noise:** _The kinds of false positives that show up most often_

## Known Blind Spots

_What this analytic does not catch, even when it is working correctly. The reader needs to know the limits, not just the strengths._

- _e.g., Encrypted DNS over HTTPS is invisible to this detection._
- _e.g., Slow, low-volume beaconing falls below the volume threshold._

## Dependencies

_What this analytic needs to keep running. Listed plainly so a non-engineer can understand the impact when something breaks._

- _Data sources_
- _Enrichment feeds_
- _CMDB or directory lookups_

## Contact

_Who to talk to if the analytic misbehaves, who to ask for tuning changes, who owns the keep/kill decision._

---

**One-page rule:** If this artifact is longer than one printed page, cut something. The point is that anybody on or near the SOC can read it in two minutes and walk away knowing what the analytic does.
