# Data Source Inventory

> Catalog of available data sources with assessments of retention, completeness, linkability, latency, and quality.

## Data Sources

### DNS Query Logs

| Field | Value |
|-------|-------|
| **Description** | Passive DNS query and response logs from internal recursive resolvers. Captures query name, query type, response code, source IP, and timestamp. |
| **Platform / Location** | Splunk (`index=dns`) via Zeek sensor tap on resolver traffic |
| **Tables** | `dns.queries` |
| **Schema / Format** | Zeek DNS log format (JSON). Key fields in `dns.queries`: `ts`, `id.orig_h`, `query`, `qtype_name`, `rcode_name`, `answers` |
| **Retention** | 90 days hot, 1 year cold storage |
| **Completeness** | Full capture from primary resolvers. Branch office resolvers added Q3 2025 - coverage before that is partial. No visibility into DNS-over-HTTPS unless decrypted at proxy. |
| **Latency** | ~2 minutes from event to indexed in Splunk |
| **Linkability** | Source IP joins to DHCP/asset inventory for host attribution. No direct user linkage without correlating to authentication logs by IP+timestamp. |
| **Quality Assessment** | Reliable and well-parsed. Occasional Zeek version upgrades change field names - last happened March 2025, broke two saved searches. |
| **Volume** | ~120M events/day (~45 GB/day) |

**Analytic Dependencies:**
- DGA detection model - uses query name as primary input
- DNS tunneling heuristic - relies on subdomain length and query volume per host
- Rare domain lookup alert - stack counting on query names with < 3 unique source hosts

**Notes:**
- No response body capture for DNS-over-HTTPS. Proxy team is evaluating TLS inspection but no timeline.
- Zeek `answers` field sometimes truncated for queries with > 10 response records.

---

### Endpoint Detection and Response (EDR) Telemetry

| Field | Value |
|-------|-------|
| **Description** | Process creation, file modification, network connection, and registry events from endpoint agents. |
| **Platform / Location** | Vendor EDR console + forwarded to Splunk (`index=edr`) for a subset of event types |
| **Tables** | `edr.process_events`, `edr.network_connections`, `edr.file_events` (vendor console only - sampled in Splunk), `edr.registry_events` |
| **Schema / Format** | Vendor-specific JSON. Key fields per table: `edr.process_events` - `hostname`, `username`, `process_name`, `process_hash`, `parent_process`, `command_line`; `edr.network_connections` - `hostname`, `process_name`, `dst_ip`, `dst_port`, `direction`; `edr.file_events` - `hostname`, `process_name`, `file_path`, `action`; `edr.registry_events` - `hostname`, `process_name`, `registry_key`, `action` |
| **Retention** | 30 days in vendor console, 60 days in Splunk (process creation and network connection events only) |
| **Completeness** | ~95% endpoint coverage. Known gaps: legacy systems running unsupported OS versions (~150 hosts), and some Linux servers not yet enrolled. |
| **Latency** | Near real-time in vendor console. 3-5 minutes to Splunk. |
| **Linkability** | Hostname and username directly available. Joins to asset inventory by hostname. |
| **Quality Assessment** | Process creation events are reliable. File modification events are high-volume and noisy - filtered before Splunk ingestion, so some events are lost. Command line field occasionally truncated at 4096 characters. |
| **Volume** | ~80M events/day to vendor console, ~25M forwarded to Splunk (~18 GB/day in Splunk) |

**Analytic Dependencies:**
- LOLBin detection rules - relies on process_name and command_line fields
- Lateral movement correlation - uses network connections from EDR joined to authentication logs
- Vendor-built detections - approximately 200 vendor rules run in the EDR console

**Notes:**
- File modification events in Splunk are sampled due to volume. Full fidelity only in vendor console with a 30-day window.
- Vendor is deprecating v1 API in Q2 2026. Data forwarding pipeline will need to be updated.

---

### Proxy / Web Traffic Logs

| Field | Value |
|-------|-------|
| **Description** | HTTP/HTTPS request logs from forward proxy. Captures URL, method, status code, user agent, bytes transferred, content type. |
| **Platform / Location** | Splunk (`index=proxy`) via syslog from Zscaler |
| **Tables** | `proxy.web_traffic` |
| **Schema / Format** | Key fields in `proxy.web_traffic`: `src_ip`, `user`, `url`, `method`, `status`, `bytes_in`, `bytes_out`, `user_agent`, `content_type`, `dst_ip`, `dst_port` |
| **Retention** | 90 days |
| **Completeness** | Covers all traffic through the proxy. Does not capture traffic that bypasses the proxy (split-tunnel VPN, direct internet access from servers). Cloud workloads route through a separate proxy not currently ingested. |
| **Latency** | ~5 minutes |
| **Linkability** | `user` field populated for authenticated sessions. `src_ip` for non-authenticated. Joins to DNS by destination domain. |
| **Quality Assessment** | Generally good. `user_agent` field is sometimes missing for non-browser traffic. URL field truncated at 2048 characters. |
| **Volume** | ~200M events/day (~60 GB/day) |

**Analytic Dependencies:**
- Beaconing detection - relies on periodic callback patterns in proxy timestamps
- Data exfiltration heuristic - monitors bytes_out to uncategorized or newly registered domains
- Threat intel IOC matching - destination URLs and IPs checked against TI feed

**Notes:**
- Cloud proxy integration is planned for Q3 2026 and will roughly double proxy log volume.
- URL categorization is performed by Zscaler. Approximately 8% of destinations are uncategorized.

---

### Authentication Logs (Active Directory)

| Field | Value |
|-------|-------|
| **Description** | Windows Security Event Logs for authentication events (4624, 4625, 4648, 4768, 4769, 4771). |
| **Platform / Location** | Splunk (`index=wineventlog`) via Windows Event Forwarding (WEF) |
| **Tables** | `wineventlog.security` (filtered to authentication EventCodes 4624, 4625, 4648, 4768, 4769, 4771) |
| **Schema / Format** | Windows XML EventLog. Key fields in `wineventlog.security`: `EventCode`, `Account_Name`, `Source_Network_Address`, `Logon_Type`, `ComputerName`, `Status`, `TargetUserName` |
| **Retention** | 180 days |
| **Completeness** | Domain controllers fully covered. Member server coverage is ~80%. Workstation logon events (4624 type 2) are not forwarded due to volume. |
| **Latency** | 1-3 minutes |
| **Linkability** | `Account_Name` and `Source_Network_Address` join to asset inventory and HR data. |
| **Quality Assessment** | Reliable from domain controllers. Account names sometimes include domain prefix inconsistently (`DOMAIN\user` vs `user@domain.com`). Requires normalization. |
| **Volume** | ~15M events/day (~8 GB/day) |

**Analytic Dependencies:**
- Brute force detection rule - threshold on 4625 events per account
- Impossible travel detection - source IP geolocation on 4624 events
- Kerberoasting detection - monitors 4769 events with RC4 encryption

**Notes:**
- Workstation logon events would be valuable for lateral movement detection but volume is prohibitive with current infrastructure. Evaluating targeted collection from high-value hosts.
