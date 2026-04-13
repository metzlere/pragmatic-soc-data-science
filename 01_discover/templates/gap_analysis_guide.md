# Gap Analysis Guide

> Step-by-step reference for identifying detection blind spots and scoring gaps by threat relevance, data readiness, and feasibility. Use this after completing the Defense Coverage Matrix to prioritize where data science can add value.

## Step 1: Identify Gaps

Review the Defense Coverage Matrix and pull out every technique where:

- Detection method is **None**
- Confidence is **Low** (detection exists but you don't trust it)
- Confidence is **Medium** and the technique is high-priority for your threat model

List each gap below.

## Step 2: Score Each Gap

For each gap, score the following dimensions. Use a simple 1-3 scale (1 = Low, 2 = Medium, 3 = High).

| Gap / Technique | Threat Relevance | Data Readiness | Scope | Feasibility | Existing Coverage Overlap | Total Score | Rank |
|----------------|-----------------|----------------|-------|-------------|--------------------------|-------------|------|
| _Technique name (T####)_ | _1-3_ | _1-3_ | _1-3_ | _1-3_ | _1-3 (invert: 3 = no overlap)_ | _Sum_ | |
| | | | | | | | |

### Scoring Criteria

**Threat Relevance (1-3)**
- 3 - Known to be used by adversaries targeting your environment or sector
- 2 - Used broadly but not confirmed against your specific environment
- 1 - Theoretical or rarely observed in the wild

**Data Readiness (1-3)**
- 3 - You have the data, it's good quality, and you can access it
- 2 - Data exists but has gaps, quality issues, or access limitations
- 1 - Data is not available or not sufficient to support a detection

**Scope (1-3)**
- 3 - Easy to scope to a manageable input volume or device subset; clear filters exist
- 2 - Can be scoped with effort - requires upstream filtering, sampling, or narrowing to specific assets
- 1 - Hard to scope down; would need to process everything across all devices to be useful

**Feasibility (1-3)**
- 3 - Clear path to building a detection, known approaches exist
- 2 - Possible but requires research, experimentation, or new tooling
- 1 - No known practical approach or requires capabilities you don't have

**Existing Coverage Overlap (1-3, inverted)**
- 3 - No existing tool covers this, clear greenfield opportunity
- 2 - Partial overlap with vendor or rule-based detection
- 1 - Substantial overlap, marginal value from an additional detection

## Step 3: Rank and Prioritize

Sort by total score, highest first. The top of the list is where data science is most likely to add real value. Review the ranked list with your team and SOC leadership to validate priorities.

## Step 4: Document the Candidate List

For each gap you intend to pursue, capture:

| Field | Value |
|-------|-------|
| **Gap / Technique** | _Technique name and ATT&CK ID_ |
| **Priority Rank** | _From scoring above_ |
| **Why This Matters** | _1-2 sentences on threat relevance to your environment_ |
| **Why Existing Tools Don't Cover It** | _What's missing from current detections_ |
| **Data Available** | _What data sources (and specific tables) support this detection_ |
| **Proposed Next Step** | _Take to Phase 02 for method selection_ |

---

This prioritized candidate list is the output of Phase 01 and the input to Phase 02.
