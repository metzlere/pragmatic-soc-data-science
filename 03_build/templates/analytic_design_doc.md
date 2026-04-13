# Analytic Design Doc

> One design doc per analytic. Written before you start building, updated as you build, kept accurate as the analytic evolves. The audience is whoever has to read your code or inherit your analytic later.

## Summary

| Field | Value |
|-------|-------|
| **Analytic Name** | _Short, descriptive (e.g., `dns_tunneling_v1`)_ |
| **Source Use Case** | _Reference to the Phase 02 use case proposal and method justification_ |
| **Tier / Step** | _Tier 1, or Tier 2 Step 1/2/3/4 (must match the method justification)_ |
| **Archetype** | _Model-based / Query or pipeline_ |
| **Author** | _Who is building this_ |
| **Date** | _YYYY-MM-DD_ |
| **Status** | _Draft / In Build / Validated / Deployed_ |
| **Repo / Path** | _Where the code lives_ |

## Goal

_One paragraph. What this analytic is supposed to detect and who consumes the output._

## Inputs

| Field | Value |
|-------|-------|
| **Data Sources** | _Specific tables, indexes, or sourcetypes (e.g., `dns.queries`, `edr.process_events`)_ |
| **Time Windows** | _Baseline window, detection window, lookback for enrichment_ |
| **Population Filter** | _Which hosts, users, or segments are in scope. Be explicit about exclusions._ |
| **Volume (approx)** | _Events/day after filtering. If you do not know, find out before you build._ |
| **Refresh Cadence** | _How often the analytic runs (real-time, hourly, daily)_ |

## Features

_List the features the analytic uses. For each one, include name, derivation, and why it matters. Reference the Phase 01 feature catalog where the feature already exists. Do not redefine features that already live there._

| Feature | Derivation | Source | Why It Matters |
|---------|------------|--------|----------------|
| _e.g., `subdomain_entropy`_ | _Shannon entropy of the subdomain string_ | _`dns.queries`_ | _Tunneled traffic encodes data into subdomains, raising entropy_ |
| | | | |

## Detection Logic

_The core of the document. Describe what the analytic actually does, in the order it does it. Pseudocode or numbered steps are fine. The reader should be able to understand the detection from this section without opening the source code._

1. _Pull data from..._
2. _Aggregate by..._
3. _Compute features..._
4. _Apply..._
5. _Score / threshold / cluster..._
6. _Emit alerts where..._

If your method has a tunable parameter (threshold, contamination rate, k for clustering, etc.), name it here and say where the value comes from. Pulled from data? Picked by hand? Inherited from a paper? All valid answers, but you have to write it down.

## Output Schema

_The exact fields that come out of the analytic. This should match the Output Sketch from the use case proposal, expanded to a real schema._

| Field | Type | Description | Required |
|-------|------|-------------|----------|
| _e.g., `source_host`_ | _string_ | _Hostname of the offending host_ | _Yes_ |
| _e.g., `score`_ | _float_ | _Composite anomaly score_ | _Yes_ |
| _e.g., `evidence`_ | _object_ | _Feature values that drove the score_ | _Yes_ |

If there is a pivot link, query, or enrichment join that the output depends on, document it here. The output is not finished until an analyst can act on it without going hunting for context.

## Dependencies

_What this analytic depends on. If any of these break, the analytic breaks. These become things the team has to monitor in Phase 04._

- **Data sources:** _Reference the Phase 01 data source inventory entries_
- **Upstream pipelines:** _Enrichment jobs, lookup tables, CMDB joins_
- **External services:** _Threat intel feeds, WHOIS, passive DNS, etc._
- **Libraries / models:** _Specific versions if relevant_

## Configuration

_What is configurable. Anything in this list should live in a config file, not in the source code. DON'T HARDCODE._

- _Thresholds_
- _Window sizes_
- _Population filters and allowlists_
- _Output destinations_
- _Schedule_

## Failure Modes

_The ways this analytic can quietly stop working. Goal is to anticipate problems before they show up in production._

- **Data degradation:** _What happens if the source goes silent, gets sampled, or changes schema?_
- **Population drift:** _What happens if the in-scope population changes (new subnets, mass refresh, lab expansion)?_
- **Adversary adaptation:** _What changes in attacker behavior would defeat this detection?_
- **Benign drift:** _What new legitimate behavior could start tripping the analytic?_
- **Performance:** _Where does this fall over at higher volume? What is the breaking point?_

## Assumptions

_What you are betting on. Pull these from the use case proposal and add any new ones you discovered while building. Phase 04 will monitor whether these stay true._

- _e.g., "The four corporate resolvers handle the vast majority of internal DNS."_
- _e.g., "The CMDB host owner field is populated for at least 90% of hosts."_

## Open Questions

_Things you have not decided yet._

## Change Log

| Date | Author | Change |
|------|--------|--------|
| _YYYY-MM-DD_ | _Author_ | _Initial draft_ |

---

**Next step:** Build to the standard scaffold, then validate against the validation plan, then write the analytic profile.
