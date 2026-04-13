# Defense Coverage Matrix

> Detection coverage mapped to MITRE ATT&CK techniques for a representative enterprise SOC. This is a subset focused on the most relevant techniques - not an attempt to cover the entire framework.

## Coverage Key

**Detection Method:** Vendor, Rule/Query, Heuristic, Data-Driven, None
**Confidence Level:** High, Medium, Low, N/A

## Coverage Matrix

| ATT&CK Technique | ID | Detection Method | Confidence | Data Source | Notes |
|-------------------|----|-----------------|------------|-------------|-------|
| Phishing: Spearphishing Attachment | T1566.001 | Vendor | High | Email gateway + `edr.file_events` | Email sandbox detonation + EDR file write detection. Well-tuned, low FP rate. |
| Phishing: Spearphishing Link | T1566.002 | Vendor | Medium | Email gateway + `proxy.web_traffic` | URL rewriting catches known bad. Zero-day phishing links still get through. |
| Command and Scripting Interpreter: PowerShell | T1059.001 | Rule/Query | High | `edr.process_events` + `wineventlog.security` | Script block logging (4104) + EDR command line monitoring. Obfuscation can bypass. |
| Command and Scripting Interpreter: Windows Command Shell | T1059.003 | Rule/Query | Medium | `edr.process_events` | Monitoring for suspicious cmd.exe usage. High baseline volume makes tuning difficult. |
| Scheduled Task/Job | T1053.005 | Rule/Query | Medium | `wineventlog.security` | Monitoring 4698/4699 events. Catches basic persistence but misses tasks created via COM objects. |
| Valid Accounts: Domain Accounts | T1078.002 | Heuristic | Low | `wineventlog.security` | Impossible travel rule exists but generates excessive FPs due to VPN and proxy IP reuse. |
| Brute Force: Password Spraying | T1110.003 | Rule/Query | Medium | `wineventlog.security` | Threshold on 4625 events per source IP. Slow-and-low spraying below threshold is not detected. |
| OS Credential Dumping: LSASS Memory | T1003.001 | Vendor | High | `edr.process_events` | EDR monitors LSASS access directly. Vendor coverage is strong here. |
| Kerberoasting | T1558.003 | Rule/Query | Medium | `wineventlog.security` | Monitoring 4769 with RC4 encryption type. Works for basic kerberoasting but misses AES-based requests. |
| Remote Services: SMB/Windows Admin Shares | T1021.002 | None | N/A | - | No current detection. SMB lateral movement between workstations is a gap. |
| Lateral Tool Transfer | T1570 | None | N/A | - | No current detection for file copies between internal hosts via SMB, RDP, or WinRM. |
| Domain Trust Discovery | T1482 | None | N/A | - | No detection for tools like BloodHound or nltest domain enumeration. |
| Application Layer Protocol: DNS | T1071.004 | Heuristic | Low | `dns.queries` | Basic subdomain length rule. Catches obvious tunneling but has a high false positive rate and misses short-subdomain techniques. |
| Dynamic Resolution: DGA | T1568.002 | Data-Driven | Medium | `dns.queries` | Entropy-based DGA detection model. Performs well on randomized DGAs but misses dictionary-based DGAs. Needs retraining. |
| Exfiltration Over Web Service | T1567 | None | N/A | `proxy.web_traffic` | No current detection for data exfiltration over legitimate web services (cloud storage, paste sites). |
| Exfiltration Over C2 Channel | T1041 | None | N/A | - | No volumetric or behavioral exfiltration detection. Dependent on C2 being detected first. |
| Data Staged: Local Data Staging | T1074.001 | None | N/A | - | No detection for local staging behavior (large archive creation, file aggregation). |
| Ingress Tool Transfer | T1105 | Heuristic | Low | `proxy.web_traffic` | URL categorization-based blocking. Misses downloads from uncategorized or compromised legitimate sites. |
| Proxy: External Proxy | T1090.002 | None | N/A | - | No detection for use of external proxy services to tunnel traffic. |
| Account Discovery | T1087 | None | N/A | - | No detection for enumeration of local or domain accounts via net.exe, LDAP queries, etc. |

## Summary

| Detection Method | Count | High Confidence | Medium Confidence | Low Confidence |
|-----------------|-------|----------------|-------------------|----------------|
| Vendor | 3 | 2 | 1 | 0 |
| Rule/Query | 5 | 1 | 3 | 0 |
| Heuristic | 3 | 0 | 0 | 3 |
| Data-Driven | 1 | 0 | 1 | 0 |
| None | 8 | - | - | - |

## Observations

- Vendor tooling (EDR, email gateway) provides strong coverage for known-bad artifacts and endpoint-level threats, but has limited visibility into network-level behaviors and lateral movement.
- Rule-based detections cover common post-exploitation techniques but struggle with evasion and low-and-slow variants.
- Heuristic detections exist for DNS abuse and tool transfer but all are low-confidence with high false positive rates - these are candidates for replacement with data-driven approaches.
- **Lateral movement is the most significant gap.** No detection for SMB-based movement, tool transfer, or internal reconnaissance. This is a high-priority area given the threat model.
- **Exfiltration detection is almost nonexistent.** No volumetric or behavioral detection for data leaving the network over web services or C2 channels.
- The existing DGA model is the only data-driven analytic in production and needs retraining to cover dictionary-based DGA variants.
