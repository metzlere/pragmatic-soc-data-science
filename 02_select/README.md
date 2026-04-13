# Phase 02: Select - Pass the Complexity Gate

You finished Phase 01 with a prioritized list of detection gaps. Phase 02 is about turning each gap into a well-framed use case and choosing the simplest method that can actually solve it.

The default instinct in data science is to grab the most sophisticated tool/method available because they're cool and you probably want to impress people. That instinct is wrong for SOC work. Complex methods carry complex operational costs like a requirement for labeling data, retraining pipelines, drift monitoring, model explainability, etc. Every step up the ladder needs to earn its place. The Complexity Gate exists to enforce that discipline before any code gets written.

The output of this phase is, for each gap you decide to pursue, an approved use case with a justified method at the appropriate level of complexity. That decision is the input to Phase 03.

---

## Artifacts

| Artifact | Template | Example |
|----------|----------|---------|
| Complexity Gate Flowchart | [`templates/complexity_gate_flowchart.md`](templates/complexity_gate_flowchart.md) | [`examples/complexity_gate_flowchart.md`](examples/complexity_gate_flowchart.md) |
| Use Case Proposal | [`templates/use_case_proposal.md`](templates/use_case_proposal.md) | [`examples/use_case_proposal.md`](examples/use_case_proposal.md) |
| Method Justification | [`templates/method_justification.md`](templates/method_justification.md) | [`examples/method_justification.md`](examples/method_justification.md) |

The Complexity Gate Flowchart is a reference document and it doesn't get filled out per use case. The example version shows the gate walked through for a specific gap so you can see how the reasoning is supposed to look in practice. The Use Case Proposal and Method Justification are filled out once per candidate gap.

---

## How to Work Through This Phase

This is sequential. You frame the use case first, then run it through the gate. Doing it in the other order is how you end up with a method looking for a problem.

### Step 1: Frame the Use Case

**Artifact:** `use_case_proposal.md`

Pull a candidate off the list from Phase 01 and write it up as a concrete use case. The point of this step is to force precision before you start thinking about methods. A gap like "DNS tunneling" is not yet a use case. A use case answers:

- **What specifically are we detecting?** Not the technique label, the actual behavior. "Hosts performing DNS queries with high-entropy subdomains at sustained volume to a small number of parent domains" is solid. "DNS tunneling" is not.
- **Who is the consumer?** Triage analysts? Threat hunters? An enrichment pipeline? This shapes how the output needs to look and how much noise is acceptable.
- **What does success look like?** Define this in terms an analyst would recognize. Number of true positive investigations per month, replacement of an existing noisy rule, coverage of a previously blind technique, etc.
- **What's in scope and what's explicitly out?** Which data, which time window, which population of hosts or users? Saying what you're *not* trying to catch is also important.
- **What are the constraints?** Volume limits, latency requirements, retention windows, data sources you can't touch, populations you can't monitor.
- **What does an alert look like in the analyst's hands?** Define what the output needs include in order to be actionable. 

If you can't answer these clearly, the gap isn't ready for Phase 02 yet. Go back to Phase 01 and refine it.

### Step 2: Run the Use Case Through the Complexity Gate

**Artifact:** `complexity_gate_flowchart.md` (reference) → `method_justification.md` (output)

With the use case framed, take it through the gate. The gate begins with one question:

> **Can you fully specify the detection logic without looking at historical data?**

- **If yes → Tier 1: Deterministic Detection.** Write the rule or query. There is no learning, no baselines, no drift. This is the right answer more often than data scientists want to admit. Document the decision and exit the phase. The detection still benefits from being captured in this framework so its assumptions and rationale are preserved. If you're not responsible for writing rules, pass this off to the right team.
- **If no → Tier 2: Data-Driven Detection.** The detection depends on patterns in observed data. Enter the escalation ladder at Step 1 (Counting & Frequency) and only move up when you can justify why the current step cannot solve the problem.

The ladder, in order:

1. **Counting & Frequency** - stack counting, least-frequency-of-occurrence, long-tail analysis, rarity scoring.
2. **Statistical Baselines** - z-scores, moving averages, percentile thresholds, periodicity, entropy with static cutoffs.
3. **Multi-Dimensional Anomaly Detection** - Isolation Forest, DBSCAN, clustering, peer-group comparison.
4. **Supervised Models** - Random Forest, gradient boosting, neural networks, anything trained on labels.
_Note: the examples provided are not exhaustive, of course, just some of the more common techniques/methods/models_

The full flowchart with escalation criteria lives in `templates/complexity_gate_flowchart.md`. Use it as your reference while filling out the method justification.

### Step 3: Document the Method Justification

**Artifact:** `method_justification.md`

This is the output that closes Phase 02. For the chosen method, document:

- **Tier and step selected** - Tier 1, or Tier 2 Step 1/2/3/4.
- **The reasoning at each rung you considered** - Even if you start at Step 1 and stay there, document why. If you escalated, document what made the lower step insufficient. The point is to make the decision auditable and reversible. Six months from now when someone asks "why didn't we just use a threshold?" the answer should already be in this document.
- **What data the method needs** - Which sources, which features (referencing the Phase 01 feature catalog where possible), what time windows.
- **What you expect the method to produce** - Not just an alert. Score? Ranked list? Population-level summary? Per-host? Per-user?
- **Known risks and assumptions** - Things you're betting on being true. These become the things to watch for in Phase 04.
- **Approval** - Who signed off, when, and any conditions attached to that approval.

Approval is not a formality. It's the moment where someone other than the person proposing the work confirms that the use case is worth pursuing and the method is appropriate. In a small team this might be a peer review. In a larger organization it might involve detection engineering or SOC leadership. Either way, someone other than the author needs to look at it.

---

## A Note on Tier 1 Detections

If the answer to the gate question is yes (you can fully specify the logic without looking at historical data) then the right answer is to go write the rule. Data science isn't doing the detection, but it might still inform it. A common pattern is to use a Tier 2 method as a discovery tool (find the unusual things) and then convert the findings into a Tier 1 rule (now that we know what to look for, just look for it). When that happens, the Tier 1 rule is the production detection and the Tier 2 work was scaffolding. That's still a successful outcome and not a failure to use enough data science.

---

## When Is This Phase Done?

This phase is complete when, for each candidate you chose to pursue, you have:

- A use case proposal that someone outside your head could read and understand
- A method justification that names a specific tier and step on the ladder
- Documented reasoning for why simpler methods were rejected (if any were)
- Approval from whoever owns that decision in your organization

You should be able to look at the chosen method and explain in one or two sentences why anything simpler would not work. If you can't, you haven't earned the complexity yet so go on back down the ladder.
