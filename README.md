# Pragmatic Data Science for the SOC

**A practitioner's guide for selecting, building, and operating cybersecurity analytics**

---

> This repository accompanies a presentation submission to the Military Operations Research Society (MORS) AI Workshop, 20-23 April 2026 in Pittsburgh, PA. The abstract below is reproduced from that submission.

**Abstract**:
Data science teams embedded within Security Operations Centers (SOCs) often lack a structured methodology for developing and operationalizing analytics. As a result, they may produce capabilities that duplicate existing detection systems, generate excessive noise, or fail to integrate into analyst workflows. This can lead to "science projects" that do not generate meaningful results, eroding the SOC's belief in the value of data science to provide operationally valuable capabilities. Much of the literature on applied data science and machine learning for cybersecurity tends to focus on publication novelty and specific techniques over operational applicability, and many proposed approaches do not hold up in realistic SOC environments. Therefore, the barrier to effective data science in the SOC is methodological and organizational, not algorithmic. This work proposes a four-phase lifecycle for integrating data science into SOC operations: Discover, Select, Build, and Evaluate. The lifecycle covers identifying analytic opportunities, engineering detections that are contextualized and relevant to the SOC, evaluating the effectiveness of the detections, and retiring capabilities that no longer provide value. Beyond the framework itself, it contributes a practitioner-oriented package of templates and supporting artifacts designed to help teams apply the lifecycle in practice. It is intended to complement existing SOC maturity models by specifying how a data science capability can function within a production operational security environment.

---

## Intended Audience

**Primary audience:** Data scientists and SOC analysts who want to build analytics to find threats in their environment. If you've been told "go do data science for the SOC" and aren't sure where to start, this can help.

**Also useful for:** Detection engineering teams integrating analytical methods, threat hunt teams formalizing their processes, and SOC leadership standing up or maturing a data science capability.

---

## Framework Overview

The framework is organized into four sequential phases. Each phase produces specific artifacts that feed the next phase. Example artifacts and templates are included in the repository.

| Phase | Question | You're done when you have... |
|-------|----------|------------------------------|
| **01 Discover** | Where can data science add value? | A prioritized list of detection gaps |
| **02 Select** | What is the right method for this gap? | An approved use case with a justified method |
| **03 Build** | How do we build it to production standard? | A tested, documented detection |
| **04 Evaluate** | Is this analytic working well enough to keep? | An explicit keep/kill decision |

---

## Lessons Learned

These lessons come from experience standing up a data science capability for defensive cyber operations. The same questions come up every time: What should we build? How should we build it? How do we make it actually useful to analysts? This framework is shaped by those lessons, and understanding them will help explain why it's structured the way it is.

1. **Every organization is different.** What is the best way to operationalize data science for cybersecurity? It depends. You need to do the legwork to arrive at the answer, and that answer is completely unique to your organization. Understand your mission, know what you're protecting and why (as described in MITRE's *Eleven Strategies of a World-Class Cybersecurity Operations Center*), find the gaps in your detections, know your unique adversaries, and build the things that make sense given all of that context.

2. **Fill gaps, don't duplicate.** Map and understand what you see already before building new detections. Data science in cybersecurity fills in gaps. It is not intended to replace existing capabilities that are already effective. Don't build a malware detection model when your EDR already does that well. Know what your current detections cover, find the blind spots, and focus your effort there.

3. **Keep it simple.** The simplest method that works always wins. Write the SQL query before you reach for a neural network. If a threshold or a rule can solve the problem, let it. Save the complexity for problems that genuinely demand it.

4. **Prioritize precision over recall.** Context matters and this isn't universally true, but many outputs produced by advanced analytics are inherently noisy. If you prioritize recall over precision, you will quickly hit alert fatigue. Signature and rule-based detections cover the vast majority of potential malicious activity. Advanced analytics can cover the gaps, but if you treat the outputs like just another alert stream for analysts to process, you will quickly lose confidence in the detections. Tune heavily and bias toward precision.

5. **Make outputs actionable.** An analytic output is only useful if the person receiving it has enough context to act on it. No one can look at a netflow table with source IP and destination IP and decide what to investigate. For every analytic you build, identify the specific data (destination ports, ASNs, geo, host process, user context, etc.) that someone needs to make a decision and deliver it alongside your results.

6. **Learn the domain.** If you expect to build meaningful analytics, you must be committed to learning the cybersecurity domain. You cannot select the right source data, clean it, engineer features, choose the right model, and analyze the outputs without a baseline understanding of cybersecurity. And you cannot expect cyber analysts to take your outputs seriously if you can't explain them. Cybersecurity is a deep domain and you won't learn everything overnight, but you must commit to the process.

---

## How to Use This

This repo is meant to be a comprehensive starting point, but not a prescription. Every organization has different constraints, maturity levels, and priorities. Some of the phases, artifacts, or templates here will fit naturally into your workflow. Others won't make sense for your team, and that's fine. Take what works for you and leave the rest.

You don't need to adopt every phase or fill out every template on day one. But working through the structure forces you to think about the things that matter before you start writing code. What problem you're actually solving, whether it's worth solving, and how you'll know if the thing you built is working. 

### Starting small

The full framework has 16 artifacts across four phases. That is a lot. Lesson 3 applies here too. The simplest process that works wins. If you try to adopt all of it at once, you will stall out before you actually build anything. Here is the minimum path to get one analytic from idea to production with the discipline the framework is designed to enforce:

1. **`gap_analysis_guide.md`** (Phase 01) - Figure out where the gaps are.
2. **`method_justification.md`** (Phase 02) - Run the Complexity Gate. This is the single most important artifact in the framework. It forces you to justify your method choice before you write a line of code.
3. **`analytic_design_doc.md`** (Phase 03) - Design and build the detection.
4. **`decision_review.md`** (Phase 04) - Once the analytic is in production, force a keep/kill decision some regular cadence.

That is four documents. Everything else adds rigor and structure as your team matures, but none of it is required to get started.

### Team artifacts vs. per-analytic artifacts

Not everything here is per-analytic overhead. The Phase 01 artifacts (data source inventory, feature catalog, defense coverage matrix) are team-level documents. You build them once and maintain them over time. They are a shared picture of what you have, what you can see, and where the blind spots are. You do not redo them every time you build a new detection.

The per-analytic artifacts are in Phases 02 through 04: the method justification, design doc, and decision review that follow a single analytic from selection through production and evaluation. The phase descriptions below make this distinction clear.

---

## Repository Structure

The repository is organized by phase (`01_discover/`, `02_select/`, `03_build/`, `04_operate/`). Each phase directory contains a `templates/` folder with blank artifacts to adapt and an `examples/` folder with filled-out references.

---

## Phase 01: Discover - Map the Detection Surface

Before building anything, data science practitioners need to understand the existing detection coverage of the SOC. This phase is designed to paint that picture through a progression of activities. These include taking inventory of data sources and assessing their quality, cataloging features and the signals that can be extracted from them, mapping current detections against MITRE ATT&CK, and identifying and prioritizing the gaps where data science can add value beyond what vendor tools and signature or rule-based detections already provide. 

The artifacts in this phase are **team-level documents**, not per-analytic overhead. You build them once and update them as your understanding of the environment evolves. They are the shared foundation that every analytic you build will reference.

### Core Artifacts

- **`data_source_inventory.md`** - A catalog assessing retention, completeness, linkability, latency, and quality for each data source. This also includes analytic dependencies, identifying which detections break if the source degrades.

- **`feature_catalog.md`** - A library of derived features useful for cybersecurity analytics. Each entry documents the feature name, formula or derivation logic, source data, the security intuition for why it matters, and relevant ATT&CK techniques. The goal here is to serve as an initial bridge to domain knowledge for data scientists entering the SOC, or for practitioners who are less experienced with data sources for threat hunting and lack the necessary intuition to derive meaningful features.

- **`defense_coverage_matrix.md`** - Detection coverage by ATT&CK technique, showing current detection method (vendor, rule, heuristic, data-driven, none) and confidence level of that detection.

- **`gap_analysis_guide.md`** - Step-by-step reference for identifying blind spots and scoring gaps by exploitability, data readiness, and feasibility.

**This phase is complete** when you have a prioritized list of detection gaps where data science can add value beyond existing capabilities. That list is the input to Phase 02.

**You don't need a complete Phase 01 to start Phase 02.** A partial data source inventory and a rough sense of where the gaps are is enough to begin selecting and building against a specific use case. Treat Phase 01 as a living set of artifacts that mature alongside the work, not a gate that has to be cleared before anyone can build anything. The risk of waiting for "complete" coverage mapping is that the team stalls out before delivering value.

---

## Phase 02: Select - Passing the Complexity Gate

When a detection gap is identified, the natural instinct for a data scientist is to jump straight to machine learning. The Complexity Gate is designed to enforce discipline regarding selection of an appropriate method to solve a detection problem. 

### The Gate

The gate begins with one question:
**Can you fully specify the detection logic without looking at historical data?**
- **If yes then end at Tier 1: Deterministic Detection.** Write the rule or query. There is no learning and there are no baselines or drift. Highly interpretable by an analyst. This is not data science, but data science may be used to inform the deterministic detection logic. For example, anomaly detection on HTTP logs finds hardcoded IPs appearing as domains in HTTP traffic. We then decide to write a query or rule to find all of these instances. 
- **If no then enter Tier 2: Data-Driven Detection.** The detection depends on patterns derived from observed data. Start at the lowest rung of the escalation ladder and you must justify each step up the ladder.

### The Ladder (Within Tier 2)
Within data-driven detection, Step 1 is not inferior to Step 4, it is simply a budget for complexity. What is the least complex way to detect the activity/behavior that is comprehensive and effective?

| Step | Name | What's Here | Escalate When |
|------|------|-------------|---------------|
| **1** | **Counting & Frequency** | Stack counting, least-frequency-of-occurrence (LFO), long-tail analysis, rarity scoring | Frequency alone cannot distinguish malicious from benign. Too many false positives at any threshold |
| **2** | **Statistical Baselines** | Z-scores, moving averages, percentile thresholds, periodicity analysis (FFT/autocorrelation), entropy with static cutoffs | If the signal is multi-dimensional. No single feature's baseline captures the behavior |
| **3** | **Multi-Dimensional Anomaly Detection** | Isolation Forest, DBSCAN, clustering, peer-group comparison across multiple features | You have labeled examples of the target behavior THAT IS REALISTIC FOR YOUR ENVIRONMENT and can demonstrate measurably better performance with supervised methods |
| **4** | **Supervised Models** | Random Forest, gradient boosting, neural networks, any classifier trained on labeled data | This requires strongest justification, labeled data, and full model management pipeline |

**This phase is complete** when you have an approved use case with a justified method at the appropriate level of complexity. That decision is the input to Phase 03.

---

## Phase 03: Build - Standardize Delivery

Phase 3 should define how approved analytics are built in a repeatable way. The point is not just to implement the detection logic. The point is to make sure new analytics can be added, reviewed, tested, deployed, and maintained without reinventing the wheel every single time.

This does not require one specific repository layout or engineering pattern. It does require a standardized analytic scaffold. New analytics should fit into the environment like puzzle pieces rather than bespoke projects. 

Each team should define a cookie-cutter structure for the analytic types they support. That structure should make clear where the analytic logic lives, how inputs are defined, how configuration is handled, how tests are organized, how outputs are produced, and how the analytic is documented.

One practical pattern is to support a small number of analytic archetypes:

- **Model-based analytics** - analytics built on shared dataset and model abstractions, so new data sources and models plug into a common training, inference, and evaluation pattern.
- **Query or pipeline analytics** - analytics that are mostly ETL, SQL, or heuristic-driven and do not need a trained model, but still follow the same standards for inputs, configuration, testing, deployment, and documentation.

Teams may choose a monorepo or another repository strategy. That is not the important part. What matters is that new analytics are built using a standard scaffold with shared expectations for metadata, dependencies, logic, configuration, validation, and deployment. This phase is intentionally less prescriptive than the others - the `standard_analytic_project_structure/` artifact does the heavy lifting by providing concrete examples and suggestions that teams can adapt to their own environment.

Exploratory projects don't necessarily need to follow these patterns until put into production, but they should have some form of a common structure to make them easy to follow and understand. Don't pass team members your `dns_dbscan_final_v2.ipynb` and expect them to understand, unless you followed more or less the same conventions that everyone on the team uses.

### Core Artifacts

- **`analytic_design_doc.md`** - End-to-end design for the analytic, including assumptions, dependencies, feature logic, output format, and failure modes.

- **`analytic_profile.md`** (template + example) - One-page communication artifact produced after build. The brief you send to the watch floor, the adjacent team, or the commander. Covers: what this detects, how it works (plain language), what an alert looks like, what to do when it fires, current reliability, and known blind spots.

- **`standard_analytic_project_structure/`** - The team's standardized analytic scaffold or cookie-cutter project structure. Each organization may define this differently, but it should be standardized to the greatest extent possible so new analytics are built and organized consistently.

- **`validation_plan.md`** - Validation plan covering detection-specific evaluation. This doesn't need to be super specific, but you need to figure out whether or not your detection is producing the results you'd expect. It's also critical to tune in order to reduce noise.

Each artifact directory includes both a template and a filled-out example for reference.

**This phase is complete** when you have a tested, documented, and validated detection built to your team's standard scaffold. The deployed analytic is the input to Phase 04.

---

## Phase 04: Evaluate - Feedback, Tuning, and Decision

Once an analytic is live, the team needs a way to collect analyst feedback, measure operational value, tune noise, and decide whether the capability is actually improving detection outcomes or just creating work. 

The question is not "did the model run?" It is "is this analytic producing enough value at an acceptable operational cost to justify continued use?" In other words, "Prove this thing needs to exist."

That requires a closed feedback loop. The analysts reviewing analytic outputs need a lightweight but structured way to say what happened when the analytic fired. Those outcomes should be reviewed on a regular cadence to answer a few practical questions:

- Is the analytic finding real behavior of interest?
- Is the alert volume manageable?
- Are threshold or scoring or other filtering changes actually reducing noise without destroying sensitivity?
- Is the environment changing in ways that invalidate the analytic?

For Tier 2 analytics, this phase is mandatory. If a data-driven analytic cannot take feedback, improve over time, and justify its operational cost, it is not production-ready.

### The process

- **Collect feedback** - Analysts record a standardized labels on alerts. These may be as simple as an suspicious/malicious/benign, or more granular to include whether the output was useful, noisy, ambiguous, etc. Note that this is different from evaluating the model itself against labeled data. This would happen in the Build phase, and is standard for ML. Here we are labeling not whether the detection correctly identified the behavior (yes, this is actually data exfiltration over DNS), but whether it's truly suspicious/malicious/benign given the context of the environment (maybe this is a benign process that moves data over DNS).
- **Tune noise deliberately** - Teams adjust thresholds, routing, suppression logic, filtering, or retraining inputs based on the collected feedback rather than intuition alone. Based on the feedback "these dns requests have encoded subdomains, but we know what the traffic is and it's expected", we know the next step is to filter that traffic out. 
- **Measure operational value** - Review whether the analytic is improving coverage, surfacing meaningful investigations, or saving analyst time relative to existing methods. Define metrics that make sense for your organization. This could be evaluated as part of existing SOC metrics like Mean Time to Detect, or something simple like counts of tickets spawned by each of the analytic outputs.  
- **Check analytic health** - Regularly review your outputs to look for drift, broken dependencies, degraded data quality, or changes in the environment that make prior assumptions invalid. If your data enrichment pipeline is broken and you can no longer see destination ASN/country for your detections, that should be identified ASAP. Consider building automation to monitor analytic health. 
- **Make a keep/kill decision** - Finally, you need to regularly ask whether your analytics are still worth the effort to produce and process. Determine whether to continue, revise, narrow scope, downgrade to ad-hoc support, replace with a simpler method, or retire entirely.

### Core Artifacts

- **`performance_scorecard.md`** (template + example) - A recurring review artifact tracking signal quality, analyst burden, actionability, drift indicators, and trendlines over time.

- **`tuning_log.md`** (SOP or template) - Record of threshold changes, suppression changes, retraining decisions, and why they were made. This prevents "mystery tuning" and makes it possible to tell whether noise is actually improving.

- **`decision_review.md`** (SOP or template) - Periodic keep/kill review documenting whether the analytic should be retained, revised, constrained, replaced, or sunset.

- **`sunset_protocol.md`** (SOP) - Criteria and process for retiring a detection: sustained low value, persistent analyst burden, environmental drift, superseded capability, or loss of required data.

### Exit Criteria

An analytic should not remain in steady-state production just because it exists. At the end of this phase, the team should be able to clearly state one of the following:

- Keep it as-is because it is providing clear value.
- Keep it, but tune or retrain it because the concept is sound and the current implementation is noisy.
- Reduce its role because it is better suited to hunts, enrichment, or contextual scoring than direct alerting.
- Replace it with a simpler method because the additional complexity is not justified.
- Kill it because it is not working well enough to earn analyst attention.

---

## Final Thoughts

The hardest part of data science in the SOC is not building the model. It's everything around it like figuring out what to build, making it useful to analysts, and having the discipline to kill it when it's no longer providing value. This framework is an attempt to make that surrounding work more structured and repeatable.

It won't solve every problem, but hopefully it gives your team a clearer path from idea to production.
