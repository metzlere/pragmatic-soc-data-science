# Use Case Proposal - Worked Example

> This example builds on Candidate 1 from the Phase 01 gap analysis (DNS Tunneling / DNS C2, T1071.004). It is paired with the Method Justification example, which walks the same use case through the Complexity Gate.

## Summary

| Field | Value |
|-------|-------|
| **Use Case Name** | DNS exfiltration / C2 detection on internal recursive resolvers |
| **Source Gap** | Candidate 1: DNS Tunneling / DNS C2 (T1071.004), Phase 01 gap analysis |
| **Author** | Example Author, Data Science |
| **Date** | 2026-04-01 |
| **Status** | Approved |

## Problem Statement

Detect internal hosts that are using DNS to move data out of the environment or to communicate with external command-and-control infrastructure. Concretely, the behavior we are trying to surface is: hosts performing sustained, high-volume DNS queries, typically with high-entropy or unusually long subdomains, to a small number of external parent domains, where the bulk of those queries return NXDOMAIN or unusual record types (TXT, NULL, CNAME chains).

We are not trying to detect "any DNS query that looks weird." We are trying to detect the *combination* of (a) abnormal query characteristics, (b) sustained volume, and (c) concentration on a small number of parent domains, on a *per-host basis*.

## Why This Matters

DNS tunneling is in the threat model for adversaries we care about, and we have evidence from incident retros that our existing subdomain-length heuristic missed at least two real cases in the past year. Analysts have largely stopped investigating the current rule's alerts because the false positive rate is too high. The detection effectively does not exist today, even though the rule is still on.

## Consumer

| Field | Value |
|-------|-------|
| **Primary Consumer** | Tier 2 triage analysts on the day shift |
| **How They'll Use It** | Investigate as alerts in the SIEM queue. The output should be triage-ready: an analyst should be able to make a triage decision in under 5 minutes per alert. |
| **Tolerance for Noise** | Low. This output replaces a noisy rule that lost analyst trust. If we re-introduce noise, we lose them again. Possibly for good. |

## Success Criteria

- Replace the existing `dns_subdomain_length_threshold` rule with measurably lower volume (< 25% of current alert count) and at least equal true-positive coverage on the two known historical cases.
- Per-alert triage time of under 5 minutes once the output schema is finalized.

## Scope

| Field | Value |
|-------|-------|
| **In Scope (Data)** | `dns.queries` table only. 30-day rolling window for host baselines, 1-day window for detection. |
| **In Scope (Population)** | Internal recursive resolver traffic only (the four corporate DNS resolvers). Excludes traffic from VPN concentrators because the host attribution there is unreliable. |
| **Out of Scope** | DNS over HTTPS / DoH (we do not have visibility into it. separate problem). External authoritative DNS. Public Wi-Fi guest segments. Lab and red-team subnets. |
| **Volume Constraints** | ~1.2B DNS queries/day across the four resolvers. Pre-aggregation per (source_host, parent_domain, hour) brings this to ~80M rows/day, which is tractable for a daily batch job. |

## Constraints

- **Latency:** Daily batch is acceptable. Real-time is not required and not worth the engineering cost given the consumer.
- **Retention:** `dns.queries` is 90 days hot. We cannot baseline beyond that.
- **PII:** Source host is allowed; source user requires a separate join through DHCP/AD lookups and is best-effort. Output must not include user attribution as a primary field.
- **Excluded populations:** Executive accounts are not excluded for this detection (DNS tunneling is a host-level, not user-level, signal).

## Output Sketch

Each alert is per `(source_host, parent_domain, day)` and must contain:

- `source_host` (with hostname resolved where possible)
- `parent_domain` (the registered domain, not the full FQDN)
- `time_window` (the hour or day the behavior was observed)
- `score` (composite score; analysts learn to recognize the score range over time)
- **Evidence fields (these are what the analyst actually reads):**
  - `query_count` over the window
  - `unique_subdomain_count`
  - `mean_subdomain_entropy`
  - `nxdomain_ratio`
  - `dominant_record_types`
- **Enrichment:**
  - `parent_domain_age` (from passive DNS / WHOIS, where available)
  - `parent_domain_asn`
  - `host_owner_team` (from CMDB)
  - Whether the host has any other recent alerts in the SIEM
- A pivot link that runs a pre-built query showing the raw queries from this host to this parent domain over the last 24 hours.

If we can't get the host pivot link working, this analytic is not deployable.

## Assumptions

- `dns.queries` remains complete and on-schema. (Tracked in the data source inventory; this analytic depends on it.)
- The four corporate resolvers continue to handle the bulk of internal DNS. If significant DoH adoption happens, coverage drops and we need to know.
- Analysts will record triage outcomes (TP/FP/benign-rare) on at least 80% of alerts, so Phase 04 has data to work with. We have a verbal commitment from the SOC manager on this.
- No more than ~50 alerts per day (and ideally much less). Above that, the consumer's noise tolerance is exceeded and the analytic effectively fails.

## Open Questions

- Should we treat short, low-volume tunneling (e.g., a Cobalt Strike DNS beacon at very low rate) as in scope? Probably yes, but it will be much harder to detect and may need its own use case.
- How do we handle CDN and ad-tech parent domains that legitimately produce high entropy subdomains and high query volume? These are the obvious false positive class. Need an allowlist or category-based filter to be determined during build.

---

**Next step:** Approved on 2026-04-03 by SOC detection engineering lead. Proceed to `method_justification.md` to walk this use case through the Complexity Gate.
