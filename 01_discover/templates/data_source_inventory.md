# Data Source Inventory

> Catalog of available data sources with assessments of retention, completeness, linkability, latency, and quality. Update this as data sources are added, removed, or change in quality.

## Data Sources

### [Data Source Name]

| Field | Value |
|-------|-------|
| **Description** | _What this data source captures_ |
| **Platform / Location** | _Where it's ingested (SIEM, data lake, etc.) and how to access it_ |
| **Tables** | _Specific tables/indexes/sourcetypes (e.g., `schema.table_name`). List all that belong to this source._ |
| **Schema / Format** | _Format (JSON, CEF, syslog, etc.) and key fields, referenced by table name when there are multiple_ |
| **Retention** | _How far back you can query_ |
| **Completeness** | _Full capture, sampled, or known gaps? Any missing fields?_ |
| **Latency** | _Time from event to queryable (real-time, minutes, hours)_ |
| **Linkability** | _Join keys available (IP, hostname, user, session ID, etc.)_ |
| **Quality Assessment** | _Parsing issues, format inconsistencies, known problems_ |
| **Volume** | _Approximate daily volume (events/day or GB/day)_ |

**Analytic Dependencies:**
<!-- Which existing detections or analytics rely on this source? If this source degrades, what breaks? -->

- _Detection/analytic name - brief description of dependency_

**Notes:**
<!-- Anything else relevant: planned changes, known vendor limitations, upcoming migrations, etc. -->

---

<!-- Copy and repeat the block above for each data source -->
