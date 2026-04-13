# Defense Coverage Matrix

> Detection coverage mapped to MITRE ATT&CK techniques. Shows what you're currently detecting, how, and how confident you are in each detection. Focus on the techniques relevant to your mission and adversaries - you don't need to cover every technique in the framework.

## Coverage Key

**Detection Method:**
- **Vendor** - Covered by a commercial tool (EDR, SIEM correlation rule, etc.)
- **Rule/Query** - Custom deterministic detection (Sigma rule, SIEM query, scheduled search)
- **Heuristic** - Threshold or logic-based detection that isn't purely signature-based
- **Data-Driven** - Analytics derived from observed data (statistical baselines, ML models, etc.)
- **None** - No current detection

**Confidence Level:**
- **High** - Reliable detection with acceptable false positive rate
- **Medium** - Detection exists but has known gaps, tuning issues, or limited validation
- **Low** - Detection exists in name only, generates excessive noise, or has not been validated
- **N/A** - No detection in place

## Coverage Matrix

| ATT&CK Technique | ID | Detection Method | Confidence | Data Source | Notes |
|-------------------|----|-----------------|------------|-------------|-------|
| _Technique name_ | _T####_ | _Vendor / Rule / Heuristic / Data-Driven / None_ | _High / Medium / Low / N/A_ | _Specific table(s), e.g. `dns.queries`_ | _Known gaps, tuning status, vendor limitations_ |
| | | | | | |
| | | | | | |

## Summary

| Detection Method | Count | High Confidence | Medium Confidence | Low Confidence |
|-----------------|-------|----------------|-------------------|----------------|
| Vendor | | | | |
| Rule/Query | | | | |
| Heuristic | | | | |
| Data-Driven | | | | |
| None | | | | |

## Observations

<!-- What stands out? Where are the clusters of low confidence or no coverage? Any patterns? -->
