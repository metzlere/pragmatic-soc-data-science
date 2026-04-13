# Complexity Gate Flowchart - Worked Example

> The flowchart itself is a reference document, not a per-use-case artifact, and it doesn't really get "filled in." This example exists to show what walking the gate *looks like* in practice on a real problem, so that practitioners can see the reasoning style expected in their own Method Justifications. It uses the same DNS exfiltration / C2 use case as `use_case_proposal.md` and `method_justification.md`.
>
> If you want the formal per-use-case record of the decision, see `method_justification.md`. This file is the narrative version of the same walk.

---

## The Use Case (One-Line Recap)

Detect internal hosts whose DNS queries to a single parent domain show abnormal entropy, volume, and record-type behavior together, indicative of DNS tunneling or DNS-based C2.

## Walking the Gate

### Question: Can we fully specify the detection logic without looking at historical data?

**Answer: No.**

We can describe what the behavior *looks like* in the abstract: high entropy subdomains, sustained query volume, NXDOMAIN-heavy, unusual record types, concentrated on a small parent domain footprint. But we cannot pick the thresholds for any of those features without knowing what is normal in our environment. CDNs produce high-entropy subdomains. Telemetry services produce sustained DNS volume. Antivirus update clients produce NXDOMAIN-heavy patterns when products are misconfigured. There is no a-priori threshold we can write down that doesn't either drown in false positives or miss real tunneling.

That answer puts us in **Tier 2: Data-Driven Detection**. We start at Step 1.

### Step 1 - Counting & Frequency

**The simplest version of this:** Stack-rank `(host, parent_domain)` pairs by query count over a rolling 24-hour window. Alert on the top N. As an alternative or complement, alert on parent domains that are new for a host (never seen in the prior 30 days).

**Why this is the natural first try:** Counting is cheap, fast, and highly interpretable. An analyst can read the alert and immediately understand it: "this host queried this domain 47,000 times yesterday, that's a lot." If that turned out to be sufficient, we'd be done.

**Why it isn't sufficient here:** We ran the counting approach against a week of production DNS to see what the alert population looks like, and the answer is that the top of the volume distribution is dominated entirely by legitimate high-volume DNS: CDN edge nodes, telemetry endpoints, OS update infrastructure, ad-tech. These services routinely see hosts make tens of thousands of queries per day. Real DNS tunneling sits *inside* that volume, not above it. The two known historical incidents in our environment didn't even break into the top 100 hosts by total query count on the days they occurred.

The "never seen before" variant does slightly better but suffers a different problem: our environment generates thousands of new (host, parent_domain) pairs per day from normal browsing, contractor activity, and short-lived ad-tech domains. Pure novelty produces alert volumes that are an order of magnitude over our budget.

We could keep adding filters and exclusions to the counting approach, but at the point where the filters start carrying the detection, we've stopped doing counting and started doing baselining-by-hand. That's a sign to escalate, not to keep patching.

**Decision: escalate to Step 2.**

### Step 2 - Statistical Baselines

**The version we'd build:** For each `(host, parent_domain, day)`, compute a small set of features: query count, unique subdomain count, mean subdomain entropy, NXDOMAIN ratio, and the share of unusual record types. Compare each feature against the host's own 30-day baseline using a robust z-score (median and median absolute deviation, so that one anomalous day doesn't poison the baseline). Combine the per-feature z-scores into a composite. Alert when the composite score crosses a tuning threshold. Pre-filter parent domains belonging to allowlisted categories (CDN, ad-tech, OS telemetry) before scoring, because their "normal" behavior overwhelms the signal.

**Why this is the right level:** The behavior of interest only emerges when several features deviate at once. A host with high entropy *and* sustained volume *and* an unusual record-type mix on a single parent domain is doing something that legitimate services don't do, even though *each individual feature* can be explained away by some normal use case. Per-feature statistical baselines, scored independently and combined, capture exactly that pattern, and they do it without requiring us to learn joint distributions or train a model.

The other thing this gets us is full per-feature explainability. When an alert fires, the analyst sees five numbers and a baseline for each. They can read the alert and know precisely *why* it scored high. That matters because the consumer for this analytic is a triage analyst with low noise tolerance, and "the model said so" alerts will not be tolerated for long.

**Validation against the success criteria:** On a replay against the two known historical cases, both incidents surface inside the top 20 daily alerts, and the alert volume on a one-week production dry run is well within the consumer's tolerance once the category allowlist is applied. This is sufficient.

**Decision: stop at Step 2.**

### Step 3 - Multi-Dimensional Anomaly Detection (Considered, Rejected)

We considered Isolation Forest on the same per-host feature vector. It would almost certainly produce slightly different rankings, and might catch edge cases that the additive composite score misses. But it would buy us very little:

- The behavior we care about is captured well by the additive composite score on the replay set.
- We lose the per-feature explainability that makes Step 2 alerts triage-friendly. "Isolation Forest scored this point at 0.91" is not an investigative starting point.
- The operational cost goes up: now there's a model object to train, store, version, and monitor.

If Step 2 fails in production for reasons we don't currently anticipate, Step 3 is where we go. But escalating preemptively would be paying complexity cost for benefit we have no evidence of needing.

**Decision: not now.**

### Step 4 - Supervised Models (Considered, Rejected)

We have two confirmed positive examples. That is not a training set. There is no realistic way to get to a Step 4 method on this use case without first running the Step 2 detection in production for several months and using analyst feedback in Phase 04 to *generate* labels. Even then, it would only be worth the operational cost if Step 2 demonstrably fails.

**Decision: not on the table.**

---

## Final Selection

**Tier 2, Step 2 - Statistical Baselines**, implemented as per-host multi-feature z-scoring with pre-filtering on a category allowlist.

The key thing this example is meant to demonstrate is the *shape* of the reasoning:

1. Start at the bottom of the ladder, even though the data scientist's instinct is to start in the middle.
2. Try the simple thing first, even just on paper, even just by inspecting the data. Often that's enough to know whether it can work.
3. When you escalate, do it because you have a concrete failure mode for the lower step, not because the higher step seems fancier.
4. Stop at the lowest step that can actually solve the problem on your replay or pilot data, not the highest step that *might* be marginally better.
5. Document the steps you considered and rejected. Future-you, or your replacement, will thank you for explaining why you didn't reach for Isolation Forest.

The formal record of this decision is in `method_justification.md`. That is the artifact that gets reviewed and approved. This narrative is just a worked example of the reasoning.
