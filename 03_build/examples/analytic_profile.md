# Analytic Profile - Worked Example

> The traveling artifact for the DNS exfiltration / C2 detection. One page. Plain language. The audience is the watch floor lead, the adjacent team, and leadership. Not the data science team.

## Header

| Field | Value |
|-------|-------|
| **Analytic Name** | DNS Tunneling v1 (`dns_tunneling_v1`) |
| **Owner** | Data Science, point of contact: Example Author |
| **Status** | In validation, scheduled to go live 2026-04-15 |
| **Last Updated** | 2026-04-07 |
| **Version** | v1.0 |

## What This Detects

Internal hosts that look like they are using DNS to either move data out of the environment or talk to external command-and-control infrastructure. It replaces an older subdomain-length rule that produced too much noise to be useful.

## How It Works

For every internal host, the analytic looks at how it talks to each external domain over the course of a day. It compares each host's behavior against its own 30-day baseline and against the rest of the organization. Hosts that suddenly send a lot of unusual-looking DNS traffic to a domain that nobody else is talking to get flagged. The detection is built from simple statistics, not a machine learning model.

## What an Alert Looks Like

| Field | Example Value |
|-------|---------------|
| `source_host` | `WIN-FIN-2841.corp.local` |
| `parent_domain` | `unusual-domain-example.net` |
| `time_window` | `2026-04-06` |
| `score` | `0.91` |
| `evidence.query_count` | `14,238` |
| `evidence.unique_subdomain_count` | `12,901` |
| `evidence.mean_subdomain_entropy` | `4.62` |
| `evidence.nxdomain_ratio` | `0.88` |
| `evidence.dominant_record_types` | `["TXT", "NULL"]` |
| `enrichment.parent_domain_age_days` | `9` |
| `enrichment.host_owner_team` | `Finance` |
| `pivot_query` | _One-click query into the SIEM showing the raw DNS for this host and domain over the last 24 hours_ |

## Current Reliability

- **Volume:** Targeting under 25 alerts per day. Validation runs against November 2025 production data have produced an average of 9 alerts per day.
- **Precision so far:** On the validation sample, roughly 7 out of every 10 alerts are either truly suspicious or worth a real triage decision. The remaining 3 are dominated by new legitimate services that have not yet been allowlisted.
- **Known noise:** New CDN vendors, new corporate telemetry tools, and any internal application that encodes information in subdomains.

## Known Blind Spots

- DNS over HTTPS is invisible to this detection. We do not see resolver-bypassing traffic.
- Slow, low-volume beaconing falls below the minimum event count. A beacon that makes one query every five minutes will not trip this analytic.
- An attacker who hides their C2 inside a parent domain that is in the top 10,000 most queried domains organization-wide will evade the rarity gate. This is a deliberate trade-off to keep noise manageable.
- Hosts that bypass the four corporate resolvers (for example, hardcoded `8.8.8.8`) are not visible.

## Dependencies

- `dns.queries` from the four corporate recursive resolvers.
- Passive DNS enrichment for parent domain age.
- ASN lookup table.
- CMDB host owner team mapping.

If any of these break or go stale, the analytic should be considered degraded until they recover. The data science team will be paged.

## Contact

- **Misbehavior, false positives, allowlist requests:** Example Author, Data Science.
- **Tuning changes:** Example Author with sign-off from the SOC detection engineering lead.
- **Keep / kill decision:** Reviewed quarterly per Phase 04. Owner is the SOC detection engineering lead.
