# Phase 01: Discover - Map the Detection Surface

Before you build anything, you need to understand what you're working with. What data do you have? What can you see? What are you already detecting? Where are the blind spots?

This phase exists because very often, data science projects in the SOC are building something that either duplicates an existing capability or targets a problem that doesn't actually matter to the mission. Both are avoidable if you do the legwork upfront.

You are going to take inventory of your data sources, catalog the features you can derive from them, map your current detection coverage, and identify the gaps where data science can actually add value. The output of this phase is a prioritized list of detection gaps. In other words, a clear picture of where the opportunities are. That list becomes the input to Phase 02.

---

## Artifacts

| Artifact | Template | Example |
|----------|----------|---------|
| Data Source Inventory | [`templates/data_source_inventory.md`](templates/data_source_inventory.md) | [`examples/data_source_inventory.md`](examples/data_source_inventory.md) |
| Feature Catalog | [`templates/feature_catalog.md`](templates/feature_catalog.md) | [`examples/feature_catalog.md`](examples/feature_catalog.md) |
| Defense Coverage Matrix | [`templates/defense_coverage_matrix.md`](templates/defense_coverage_matrix.md) | [`examples/defense_coverage_matrix.md`](examples/defense_coverage_matrix.md) |
| Gap Analysis Guide | [`templates/gap_analysis_guide.md`](templates/gap_analysis_guide.md) | [`examples/gap_analysis_guide.md`](examples/gap_analysis_guide.md) |

---

## How to Work Through This Phase

This is roughly sequential. Each step builds on the one before it. You don't need to finish one perfectly before starting the next and you'll iterate but the order matters because each artifact informs the next.

### Step 1: Take Inventory of Your Data Sources

**Artifact:** `data_source_inventory.md`

Start with what you have. Before you can think about what to detect, you need to know what data is available and how reliable it is. This sounds obvious, but most teams skip it and pay for it later when they build an analytic on a data source that turns out to be incomplete, broken, or low quality.

For every data source your SOC has access to, document:

- **What it is** - DNS logs, endpoint telemetry, netflow, proxy logs, authentication events, etc.
- **Where it lives** - What platform or SIEM ingests it? What's the schema? List the specific tables/indexes/sourcetypes (e.g., `dns.queries`, `edr.process_events`) - naming actual tables avoids ambiguity later when analytics need to reference them.
- **Retention** - How far back can you query? This matters more than you think, especially for baselining.
- **Completeness** - Are you getting all of it, or is it sampled? Are there known gaps?
- **Latency** - How fresh is the data when it hits your query layer? Real-time? Minutes? Hours?
- **Linkability** - Can you join this data source to other sources? By what key? IP? Hostname? User?
- **Quality assessment** - Is the data clean and consistent, or are there parsing issues, missing fields, format changes?
- **Analytic dependencies** - Which existing detections rely on this source? If it degrades, what breaks?

This doesn't need to be exhaustive on day one. Start with the data sources you know best. Add to it as you learn more. The point is to have a single place where someone can look and understand what data the team has to work with and how much they should trust it.

### Step 2: Catalog Your Features

**Artifact:** `feature_catalog.md`

Once you know what data you have, the next question is: what signals can you extract from it? This is where domain knowledge starts to matter. A data scientist looking at DNS logs for the first time might not know that subdomain entropy, query volume per host, or the ratio of NXDOMAIN responses are meaningful features. The feature catalog helps to bridge that gap to an extent.

For each feature, document:

- **Feature name** - Something descriptive. `subdomain_entropy`, `auth_failure_rate_per_user`, `bytes_out_to_rare_asn`.
- **Derivation logic** - How is it calculated? Include the formula or a plain-English description of the transformation.
- **Source data** - Which data source(s) does this come from? Reference the specific table name(s) where possible.
- **Security intuition** - Why does this feature matter? What behavior does it help identify? This is the most important field. If you can't explain why a feature is relevant to cybersecurity, you probably shouldn't be using it.
- **Relevant ATT&CK techniques** - Which MITRE ATT&CK techniques does this feature relate to? This helps connect features to the threat landscape.

The catalog serves two purposes. First, it's a reference for the team. When someone is building a new analytic, they should check the catalog before engineering features from scratch. Second, it's a learning tool. If you're a data scientist who is new to cybersecurity, reading through a well-built feature catalog with good security intuition descriptions will teach you a lot about what matters and why.

You don't need to catalog every possible feature upfront. Start with the ones you know are useful and grow it over time. The catalog is a living document.

### Step 3: Map Your Current Detection Coverage

**Artifact:** `defense_coverage_matrix.md`

*Note: in many orgs, the detection engineering team owns this function and will likely have an existing detection coverage product. If that exists, don't reinvent the wheel and build upon what they have by adding in the coverage provided by your analytics. If this doesn't exist already, consider the structure below.*  

Now that you understand your data and the features you can derive from it, you need to understand what you're already detecting. This step is about mapping your current detection capabilities against MITRE ATT&CK to see where you have coverage and where you don't.

For each ATT&CK technique relevant to your environment:

- **Current detection method** - Is this covered by a vendor tool (EDR, SIEM rule, etc.), a custom rule or query, a heuristic, a data-driven analytic, or not covered at all?
- **Detection confidence** - How confident are you in the detection? High confidence means you trust it to catch the behavior reliably. Low confidence means it exists but you're not sure it works well, or it generates too much noise to be useful.
- **Data source** - What data source (and specific table) supports this detection?
- **Notes** - Anything else relevant. Known gaps, tuning status, vendor limitations.

You don't need to cover every ATT&CK technique. Focus on the ones that matter for your mission and your adversaries. Be realistic about what's relevant.

The point here is to force an honest accounting of what you can actually see.

### Step 4: Identify and Prioritize the Gaps

**Artifact:** `gap_analysis_guide.md`

This is where everything comes together. You know your data, you know your features, you know what you're currently detecting. Now identify the and prioritize the gaps. The techniques, behaviors, or threat scenarios where you have no detection or low confidence.

Not every gap is worth filling. Prioritize based on:

- **Threat relevance** - Is this technique actually used by adversaries that target your environment?
- **Data readiness** - Do you have the data to build a detection for this gap? Is the data good enough? If you don't have the data, that's a different problem to solve first.
- **Scope** - Can we scope this gap to something manageable? You may not be able to process every single DNS record through your analytics, for example. Consider how you could filter the input data in the analytics to something manageable. Also consider whether this gap affects all devices on the network or if you can apply it to a specific subset. 
- **Feasibility** - Can you realistically build something to detect this behavior? Some things are genuinely hard to detect, and it's better to know that upfront than to spend months on a problem that doesn't have a practical solution.
- **Existing coverage overlap** - Would filling this gap actually add value, or would it just duplicate something a vendor tool already does adequately?

Score each gap and rank them. The result is your prioritized list of analytic candidates. These are the detection problems worth solving with data science. That list is your output from this phase and the input to Phase 02, where you'll figure out the right method for each one.

---

## When Is This Phase Done?

This phase is complete when you have a prioritized list of detection gaps where data science can add value beyond existing capabilities. You should be able to look at that list and explain, for each item, why it matters, why existing tools don't cover it, and why you believe you have the data to do something about it.

You don't need perfect artifacts to move forward. You need artifacts that are good enough to make informed decisions about where to focus. You'll come back and update them as you learn more. But you need to do enough work here to avoid building the wrong thing in the next phase.
