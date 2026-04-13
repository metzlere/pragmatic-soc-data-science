# Feature Catalog

> Library of derived features useful for cybersecurity analytics. Each entry documents derivation logic, source data, security intuition, and relevant ATT&CK techniques.

## Features

### Subdomain Entropy

| Field | Value |
|-------|-------|
| **Feature Name** | `subdomain_entropy` |
| **Category** | Network |
| **Source Data** | DNS Query Logs (`dns.queries`) |
| **Derivation Logic** | Shannon entropy of the subdomain portion of the query name (everything left of the registered domain). `H = -Σ p(x) log2(p(x))` over the character distribution of the subdomain string. |
| **Security Intuition** | Algorithmically generated subdomains (used in DGA-based C2 and DNS tunneling) tend to have high entropy because they encode data or use pseudo-random strings. Legitimate subdomains (`mail`, `vpn`, `login`) tend to have lower entropy because they use natural language. High subdomain entropy is one of the strongest single indicators of DNS abuse. |
| **ATT&CK Techniques** | T1071.004 (Application Layer Protocol: DNS), T1568.002 (Dynamic Resolution: Domain Generation Algorithms) |
| **Value Range** | Legitimate: typically 1.5-3.5. Suspicious: > 3.5. Encoded/tunneling: often > 4.0. |
| **Known Limitations** | CDN subdomains and cloud service URLs can have high entropy without being malicious (e.g., `a]1b2c3d4.cloudfront.net`). Base64-encoded tokens in legitimate SaaS URLs also trigger. Always evaluate in combination with other features. |

---

### Query Volume Per Host (Windowed)

| Field | Value |
|-------|-------|
| **Feature Name** | `query_volume_per_host_1h` |
| **Category** | Network |
| **Source Data** | DNS Query Logs (`dns.queries`) |
| **Derivation Logic** | Count of DNS queries per source IP within a 1-hour sliding window. Can be further broken down by unique query names vs. total queries. |
| **Security Intuition** | Hosts performing DNS tunneling or DGA beaconing generate significantly more DNS queries than normal workstations. A spike in query volume - especially to unique domains - often indicates automated or malicious behavior. Useful as a filtering feature to reduce the candidate set before applying more expensive analysis. |
| **ATT&CK Techniques** | T1071.004 (Application Layer Protocol: DNS), T1048.001 (Exfiltration Over Alternative Protocol: Exfiltration Over Symmetric Encrypted Non-C2 Protocol) |
| **Value Range** | Typical workstation: 200-800 queries/hour. Servers (AD, internal DNS): 2,000-10,000+. Anomalous: context-dependent, but > 3 standard deviations from peer group baseline is a reasonable starting point. |
| **Known Limitations** | Servers running services that make heavy DNS lookups (mail servers, web crawlers, security tools) will naturally have high query volumes. Peer-group comparison is more useful than a global threshold. |

---

### Auth Failure Rate Per User

| Field | Value |
|-------|-------|
| **Feature Name** | `auth_failure_rate_per_user_1h` |
| **Category** | Identity |
| **Source Data** | Authentication Logs - Active Directory (`wineventlog.security`) |
| **Derivation Logic** | Count of Event ID 4625 (failed logon) per `Account_Name` per 1-hour window, divided by total authentication attempts (4624 + 4625) for the same account and window. |
| **Security Intuition** | A high failure rate for a single account in a short window is a classic indicator of brute force or password spraying. The rate is more informative than the raw count because it accounts for accounts that legitimately authenticate frequently. A service account with 5 failures and 50,000 successes is very different from a user account with 5 failures and 2 successes. |
| **ATT&CK Techniques** | T1110.001 (Brute Force: Password Guessing), T1110.003 (Brute Force: Password Spraying) |
| **Value Range** | Normal: < 5% failure rate. Suspicious: > 20% sustained over an hour. Password spray: often shows as moderate failure rate (10-30%) spread across many accounts. |
| **Known Limitations** | Account lockout policies may cap the observable failure count. Cached credentials on laptops can generate failed logon events when passwords change, creating false signal. Normalize for known lockout thresholds. |

---

### Bytes Out to Rare ASN

| Field | Value |
|-------|-------|
| **Feature Name** | `bytes_out_to_rare_asn` |
| **Category** | Network |
| **Source Data** | Proxy / Web Traffic Logs (`proxy.web_traffic`), enriched with MaxMind or similar GeoIP/ASN database |
| **Derivation Logic** | Sum of `bytes_out` per source host to destination ASNs that appear in fewer than N unique source hosts over the trailing 30 days. "Rare" threshold is environment-specific - start with ASNs seen by fewer than 5 hosts. |
| **Security Intuition** | Data exfiltration often targets infrastructure in ASNs that are not commonly accessed by the organization. If a single host is sending significant data to an ASN that no one else communicates with, that's worth investigating. The combination of volume (bytes) and rarity (ASN popularity) is more informative than either metric alone. |
| **ATT&CK Techniques** | T1041 (Exfiltration Over C2 Channel), T1567 (Exfiltration Over Web Service) |
| **Value Range** | Highly environment-specific. Baseline per host, then flag outliers. Most hosts send 0 bytes to rare ASNs. Any sustained transfer > 10 MB to a rare ASN is worth a look. |
| **Known Limitations** | Cloud services frequently change ASN assignments. A new SaaS product adopted by one team can look like exfiltration until it becomes "normal." Regular updates to the baseline are essential. Also requires reliable ASN enrichment - if the GeoIP database is stale, results degrade. |

---

### Process Execution Rarity

| Field | Value |
|-------|-------|
| **Feature Name** | `process_execution_rarity` |
| **Category** | Endpoint |
| **Source Data** | EDR Telemetry (`edr.process_events`) |
| **Derivation Logic** | For each `process_hash` observed on a host, calculate the percentage of endpoints in the environment that have executed that hash in the trailing 30 days. Rarity = 1 - (hosts_with_hash / total_hosts). |
| **Security Intuition** | Malware, custom tools, and attacker utilities are typically executed on very few hosts. A process that runs on 95% of endpoints is probably legitimate software. A process that runs on 0.1% of endpoints deserves scrutiny. This is essentially stack counting applied to process execution - the same principle as least-frequency-of-occurrence analysis applied to network data. |
| **ATT&CK Techniques** | T1059 (Command and Scripting Interpreter), T1204 (User Execution), T1036 (Masquerading) |
| **Value Range** | Common software: rarity < 0.5 (seen on > 50% of hosts). Uncommon but legitimate: 0.9-0.99. Rare: > 0.99 (seen on < 1% of hosts). |
| **Known Limitations** | Developer machines and IT admin workstations will naturally run rare processes (custom scripts, admin tools). Segment by role or department for peer-group comparison. Also, a hash-only approach misses living-off-the-land techniques where the binary is legitimate but the usage is not - combine with command line analysis for better coverage. |

---

### Beaconing Periodicity Score

| Field | Value |
|-------|-------|
| **Feature Name** | `beacon_periodicity_score` |
| **Category** | Network |
| **Source Data** | Proxy / Web Traffic Logs (`proxy.web_traffic`) or Firewall Logs |
| **Derivation Logic** | For each (source host, destination domain) pair, collect the inter-request intervals over a 24-hour window. Compute the coefficient of variation (standard deviation / mean) of the intervals. A low coefficient of variation indicates regular, periodic callbacks. Optionally apply FFT or autocorrelation to detect periodicity with jitter. |
| **Security Intuition** | Command-and-control implants typically beacon at regular intervals - every 30 seconds, every 5 minutes, etc. Human browsing is irregular. A connection pattern with low variance in its timing is a strong indicator of automated C2 communication, especially when combined with small, consistent payload sizes. |
| **ATT&CK Techniques** | T1071.001 (Application Layer Protocol: Web Protocols), T1573 (Encrypted Channel) |
| **Value Range** | Coefficient of variation < 0.1 is highly periodic (strong beacon signal). 0.1-0.3 is moderately periodic. > 0.5 is irregular (likely human or non-beacon). Sophisticated C2 adds jitter, which increases the coefficient - autocorrelation-based methods handle this better. |
| **Known Limitations** | Software update checks, heartbeat monitors, and cloud sync services (OneDrive, Dropbox) beacon on regular intervals and will generate false positives. Maintain a whitelist of known periodic services. Time-based features are also sensitive to clock alignment in log sources - if your timestamps are inconsistent, periodicity analysis breaks. |
