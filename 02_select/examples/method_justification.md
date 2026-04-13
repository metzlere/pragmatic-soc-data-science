# Method Justification - Worked Example

> This example walks the DNS exfiltration / C2 use case (see `use_case_proposal.md`) through the Complexity Gate. It is intentionally written to show what the reasoning looks like when you escalate up the ladder and where it stops.

## Summary

| Field | Value |
|-------|-------|
| **Use Case** | DNS exfiltration / C2 detection on internal recursive resolvers (`use_case_proposal.md`) |
| **Author** | Example Author, Data Science |
| **Date** | 2026-04-04 |
| **Selected Tier / Step** | Tier 2, Step 2 - Statistical Baselines (per-host, multi-feature scoring) |
| **Status** | Approved |

## Gate Question

> Can you fully specify the detection logic without looking at historical data?

| Answer | Reasoning |
|--------|-----------|
| **No** | We can describe the *shape* of the behavior (high-entropy subdomains, sustained volume, concentration on a single parent domain) but the thresholds that separate malicious from benign are not knowable a priori. CDNs, ad networks, antivirus update services, and certain internal applications all generate high-entropy or high-volume DNS legitimately. We need to look at what is normal in *our* environment to set meaningful cutoffs, and we need per-host context because what's normal for a developer laptop is not normal for a kiosk. This makes it data-dependent and therefore Tier 2. |

---

## Tier 2: Ladder Walkthrough

### Step 1 - Counting & Frequency

| Field | Value |
|-------|-------|
| **Considered?** | Yes |
| **What it would look like** | Stack-rank `(source_host, parent_domain)` pairs by query count over a 24-hour window. Alert on the top N. Alternatively, alert on `(source_host, parent_domain)` pairs that have never been seen before in the 30-day baseline. |
| **Sufficient?** | **No** |
| **What specifically fails** | The top of the query-count distribution is dominated by CDNs, telemetry services, and software-update infrastructure. At any threshold low enough to catch real tunneling (which is often only a few hundred to a few thousand queries/day from a single host), we get hundreds to thousands of benign alerts per day from legitimate high-volume services. Pure rarity (never-seen-before parent domains) does slightly better but produces ~2,000–5,000 unique new parent-domain-host pairs per day in our environment, dominated by one-off browser activity, contractor traffic, and short-lived ad-tech domains. There is no threshold on counting alone that produces tractable alert volume with acceptable recall. |

### Step 2 - Statistical Baselines

| Field | Value |
|-------|-------|
| **What it would look like** | For each `(source_host, parent_domain, day)` triple, compute a small set of features: query count, unique subdomain count, mean subdomain entropy, NXDOMAIN ratio, and the share of unusual record types (TXT, NULL). For each feature, score the value against the per-host 30-day baseline using a percentile or robust z-score. Combine the per-feature scores into a single composite score (sum of z-scores above a threshold, or weighted average). Alert when the composite score exceeds a tunable cutoff. Filter known categories (CDN, ad-tech, telemetry) before scoring. |
| **Sufficient?** | **Yes** |
| **Reasoning** | The behavior we are trying to detect is the *combination* of several features being abnormal at once. Any single one of those features (entropy alone, volume alone, NX ratio alone) is benign in isolation and that's exactly why Step 1 fails. But each feature is independently meaningful and interpretable, and we don't need to model joint distributions or learn cluster shapes to combine them. A simple per-host baseline on each feature, scored independently and then combined, captures the multi-feature nature of the behavior while keeping the analytic fully explainable to an analyst (each alert can show exactly which features drove the score and by how much). On a small replay against the two known historical incidents, this approach surfaces both within the top 20 daily alerts and is well below our noise budget on a one-week dry run. |

### Step 3 - Multi-Dimensional Anomaly Detection

| Field | Value |
|-------|-------|
| **Considered?** | Briefly, then rejected. |
| **What it would look like** | Isolation Forest on the same per-host feature vector, trained per-host or against the host's peer group. |
| **Why rejected** | We don't need it. Step 2 already passes the success criteria on the replay set. Going to Isolation Forest would buy us a marginal improvement in a multi-feature joint distribution we don't actually need to model, and would cost us the per-feature explainability that makes Step 2 alerts triage-friendly. Reaching for Step 3 here would be complexity for its own sake. If Step 2 fails in production for reasons we don't currently anticipate, Step 3 is the documented next escalation. |

### Step 4 - Supervised Models

| Field | Value |
|-------|-------|
| **Considered?** | No. |
| **Why** | We have two confirmed positive cases. That is not a training set. We have no realistic source of additional labeled positives short of doing the Step 2 build, running it for several months, and *generating* labels via analyst feedback in Phase 04. Even then, supervised methods would require justifying the operational cost (training pipeline, drift monitoring, retraining cadence) over a working Step 2 detection. We are nowhere near that conversation today. |

---

## Selected Method

| Field | Value |
|-------|-------|
| **Tier / Step** | Tier 2, Step 2 - Statistical Baselines |
| **Method Description** | Per-host, multi-feature DNS scoring. For each `(source_host, parent_domain, day)`, compute query count, unique subdomain count, mean subdomain entropy (Shannon, on the leftmost label), NXDOMAIN ratio, and unusual-record-type ratio. Score each feature against the host's own 30-day baseline using a robust z-score (median and MAD). Combine per-feature z-scores into a composite score. Pre-filter parent domains belonging to allowlisted categories (CDN, ad-tech, OS/AV telemetry) using a category list maintained alongside the analytic. Alert when the composite score exceeds the tuning threshold. |
| **Required Data Sources** | `dns.queries` (Phase 01 data source inventory). Optional enrichment: passive DNS for parent domain age, CMDB for host owner, Webroot/BrightCloud category data for the allowlist. |
| **Required Features** | `subdomain_entropy`, `query_count_per_host_per_parent`, `unique_subdomain_count`, `nxdomain_ratio`, `unusual_record_type_ratio`. The first three exist in the Phase 01 feature catalog; the latter two need to be added. |
| **Output Format** | Per-`(source_host, parent_domain, day)` alert record with score, evidence fields, enrichment fields, and a pivot link, matching the output sketch in the use case proposal. |
| **Tunable Parameters** | Per-feature z-score weights, composite score cutoff, per-host baseline window length, category allowlist contents, and minimum query-count floor (to avoid scoring trivially small windows). |

## Risks and Assumptions

- **Data assumption:** `dns.queries` remains complete, on-schema, and at current latency. If parsing breaks or schema changes, the analytic silently degrades. Phase 04 needs a health check on input completeness.
- **Population assumption:** Per-host baselines assume hosts are stable enough that "the last 30 days" is a meaningful reference. This is a problem for short-lived hosts (auto-scaled VMs, contractor laptops). We may need a fallback to peer-group baselines for hosts with insufficient history. To be addressed in Phase 03.
- **Threshold assumption:** The composite score threshold that worked on the replay set will work on live data within an order of magnitude. Phase 04 will need to retune.
- **Allowlist assumption:** Category-based pre-filtering is effective enough to handle the dominant FP class (CDNs / ad-tech). If new high-volume legitimate categories emerge, the allowlist needs maintenance. This is operational toil that should be tracked.
- **Operational assumption:** Analysts will provide TP/FP feedback on at least 80% of alerts so we can tune. This was a verbal commitment in the use case proposal and needs to hold.

## Why Anything Simpler Wouldn't Work

Pure counting or rarity (Step 1) cannot separate legitimate high-volume DNS services from tunneling because the volume distributions overlap heavily. The behavior of interest only emerges when several features deviate together. High entropy *and* sustained volume *and* unusual record-type mix on the same host-parent pair. That combination cannot be expressed by any single threshold on a single feature.

## Approval

| Field | Value |
|-------|-------|
| **Reviewer** | Example Reviewer, SOC Detection Engineering Lead |
| **Date Approved** | 2026-04-05 |
| **Conditions** | Approved for build. (1) Existing `dns_subdomain_length_threshold` rule stays on until the Step 2 analytic has run in shadow mode for 30 days and demonstrated lower volume with equivalent recall on the historical cases. (2) Phase 03 must include a category allowlist mechanism. Do not deploy without it. (3) Health-check on `dns.queries` input completeness must be in place at Phase 04 cutover. |
| **Decision** | Approved |

---

**Next step:** Proceed to Phase 03 (Build) with this method selection. The analytic design doc should treat the per-host multi-feature scoring approach as the starting point and address the Phase 03 build conditions above.
