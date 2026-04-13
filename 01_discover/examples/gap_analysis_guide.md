# Gap Analysis - Worked Example

> This example builds on the Defense Coverage Matrix example. Gaps were identified from techniques with no detection or low-confidence detection, then scored and prioritized.

## Identified Gaps

Pulled from the Defense Coverage Matrix - every technique where detection method is "None" or confidence is "Low."

| # | Gap | Source |
|---|-----|--------|
| 1 | SMB/Admin Share Lateral Movement (T1021.002) | No detection |
| 2 | Lateral Tool Transfer (T1570) | No detection |
| 3 | Domain Trust Discovery (T1482) | No detection |
| 4 | DNS Tunneling / DNS C2 (T1071.004) | Low-confidence heuristic |
| 5 | Exfiltration Over Web Service (T1567) | No detection |
| 6 | Exfiltration Over C2 Channel (T1041) | No detection |
| 7 | Data Staging (T1074.001) | No detection |
| 8 | Ingress Tool Transfer (T1105) | Low-confidence heuristic |
| 9 | External Proxy (T1090.002) | No detection |
| 10 | Account Discovery (T1087) | No detection |
| 11 | Valid Accounts - Impossible Travel (T1078.002) | Low-confidence heuristic |

## Scoring

| Gap | Threat Relevance | Data Readiness | Scope | Feasibility | Coverage Overlap | Total | Rank |
|-----|-----------------|----------------|-------|-------------|-----------------|-------|------|
| DNS Tunneling / DNS C2 (T1071.004) | 3 | 3 | 2 | 3 | 3 | 14 | 1 |
| Exfiltration Over Web Service (T1567) | 3 | 3 | 2 | 2 | 3 | 13 | 2 |
| SMB Lateral Movement (T1021.002) | 3 | 2 | 2 | 2 | 3 | 12 | 3 |
| Lateral Tool Transfer (T1570) | 3 | 2 | 2 | 2 | 3 | 12 | 3 |
| Valid Accounts - Impossible Travel (T1078.002) | 3 | 3 | 1 | 2 | 2 | 11 | 5 |
| Domain Trust Discovery (T1482) | 2 | 2 | 2 | 2 | 3 | 11 | 5 |
| Ingress Tool Transfer (T1105) | 2 | 3 | 2 | 2 | 2 | 11 | 5 |
| Data Staging (T1074.001) | 2 | 2 | 2 | 2 | 3 | 11 | 5 |
| External Proxy (T1090.002) | 2 | 2 | 2 | 2 | 3 | 11 | 5 |
| Exfiltration Over C2 Channel (T1041) | 3 | 1 | 1 | 1 | 3 | 9 | 10 |
| Account Discovery (T1087) | 1 | 2 | 1 | 2 | 3 | 9 | 10 |

### Scoring Notes

- **DNS Tunneling** scores highest because we have excellent DNS data, the existing heuristic is known to underperform, and there are well-understood data-driven approaches (entropy, query volume, payload analysis) that can do better. Scope only gets a 2 because DNS volume is enormous - any analytic will need pre-aggregation or filtering to internal recursive resolvers to stay tractable.
- **Exfiltration over web services** is a close second. We have good proxy data with user attribution, and there's no current detection at all. The challenge is defining "exfiltration" vs. normal large uploads - feasibility gets a 2 because the signal-to-noise problem is real, and scope gets a 2 because at ~200M proxy events/day we'll need to filter to upload-capable categories before any analytic runs.
- **Lateral movement** (SMB and tool transfer) are tied at third. These are critical from a threat perspective, but data readiness is a 2 because we'd need to improve endpoint log collection - specifically, we'd need SMB session logs or enhanced Sysmon collection, which we don't have today. Scope is manageable since we can focus on server-to-server and workstation-to-server traffic patterns.
- **Impossible travel** drops in rank because scope gets a 1 - meaningful detection has to look at every authentication event across the whole user population, and there's no good way to narrow it without missing the cases that matter.
- **Exfiltration over C2** scores lower despite high threat relevance because data readiness, feasibility, and scope are all low - detecting exfil over an encrypted C2 channel requires detecting the C2 channel first, which is a different problem, and the search space is effectively all egress traffic.
- **Account discovery** ranks last alongside Exfil-over-C2. It's low signal in isolation, hard to distinguish from legitimate admin activity, and hard to scope down without losing the behavior of interest.

## Candidate List

Based on scoring, the following gaps are recommended as analytic candidates for Phase 02.

### Candidate 1: DNS Tunneling / DNS C2 (T1071.004)

| Field | Value |
|-------|-------|
| **Gap / Technique** | DNS Tunneling - Application Layer Protocol: DNS (T1071.004) |
| **Priority Rank** | 1 |
| **Why This Matters** | DNS tunneling is a known exfiltration and C2 technique used by adversaries in our threat model. Our existing subdomain length heuristic catches obvious cases but has a high false positive rate and misses short-subdomain and low-volume techniques entirely. |
| **Why Existing Tools Don't Cover It** | The current rule is a simple subdomain character length threshold. It doesn't account for entropy, query patterns, or temporal behavior. It generates enough noise that analysts have largely stopped investigating its alerts. |
| **Data Available** | Full DNS query logs (`dns.queries`) with 90-day hot retention. Good quality data with reliable parsing. Subdomain entropy, query volume, unique query count, and response code distributions are all derivable. |
| **Proposed Next Step** | Take to Phase 02 for method selection. This is likely a Tier 2 detection - start with stack counting and entropy features before escalating to more complex methods. |

### Candidate 2: Exfiltration Over Web Service (T1567)

| Field | Value |
|-------|-------|
| **Gap / Technique** | Exfiltration Over Web Service (T1567) |
| **Priority Rank** | 2 |
| **Why This Matters** | No detection exists for data exfiltration via legitimate cloud services (file sharing sites, paste sites, cloud storage). These services are allowed through the proxy, and an insider or compromised account could move significant data without triggering any alert. |
| **Why Existing Tools Don't Cover It** | Proxy logs capture the traffic but no analytic processes them for volumetric or behavioral anomalies. Threat intel matching only catches known-bad URLs, not exfil to legitimate services. |
| **Data Available** | Proxy logs (`proxy.web_traffic`) with user attribution, bytes transferred, destination URL, and content type. 90-day retention. Volume is high (~200M events/day) so any analytic will need efficient filtering. |
| **Proposed Next Step** | Take to Phase 02. Will likely need to combine volumetric baselines (bytes out per user to file-sharing categories) with rarity analysis (uploads to unusual destinations). |

### Candidate 3: SMB Lateral Movement (T1021.002) & Lateral Tool Transfer (T1570)

| Field | Value |
|-------|-------|
| **Gap / Technique** | SMB/Admin Share lateral movement (T1021.002) and Lateral Tool Transfer (T1570) |
| **Priority Rank** | 3 (tied) |
| **Why This Matters** | Lateral movement is the most significant overall gap in our detection posture. Post-compromise, adversaries move laterally via SMB, PsExec, WMI, and similar tools. We currently have no visibility into this. |
| **Why Existing Tools Don't Cover It** | EDR detects execution on the destination host but does not reliably correlate it with the network-level connection from the source host. No network-level detection for SMB lateral movement exists. |
| **Data Available** | Partial. We would need to enable Zeek SMB logging or deploy Sysmon with enhanced configuration to capture SMB session data. Authentication logs (`wineventlog.security`) provide some signal (type 3 logons) but not enough for reliable detection on their own. |
| **Proposed Next Step** | Take to Phase 02, but note that data collection improvements are a prerequisite. Recommend working with the engineering team to enable SMB logging before building analytics. In the interim, explore what can be done with authentication logs alone (type 3 logon patterns, source/destination pair analysis). |

---

Candidates ranked 6 and below are not recommended for immediate pursuit. They should be revisited in the next quarterly review or when data readiness improves.
