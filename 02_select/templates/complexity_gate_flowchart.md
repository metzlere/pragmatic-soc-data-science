# Complexity Gate Flowchart

> Reference for selecting the simplest method that can solve a detection problem. Use this alongside the Use Case Proposal and Method Justification artifacts. This is a process guide, not a fillable form - the method justification is where the per-use-case decisions get recorded.

## The Core Principle

The simplest method that solves the problem wins. Every step up in complexity carries operational cost: more data, more failure modes, harder to explain to analysts, harder to maintain, more places to drift. Complexity is a budget you spend reluctantly, not a goal you reach for.

A Step 1 (counting) detection is not inferior to a Step 4 (supervised model). It is simply cheaper. If both can solve the problem, the cheaper one wins every time.

---

## The Gate

Start here, with one question:

> **Can you fully specify the detection logic without looking at historical data?**

That is - can you write down, in plain English or pseudocode, exactly what malicious or suspicious activity looks like, using only your knowledge of the behavior and the data schema?

### If Yes → Tier 1: Deterministic Detection

Write the rule or query. There is no learning, no baselines, no drift, no retraining. The detection is highly interpretable by an analyst - they can read the rule and understand exactly why something fired.

This is not data science. But data science may have informed the rule. A common and successful pattern is to use a Tier 2 method to discover the pattern, then write a Tier 1 rule to detect it going forward. For example: anomaly detection on HTTP traffic surfaces a handful of clients reaching hardcoded IPs in the Host header. Once you know that pattern exists, the production detection is a one-line query for "Host header is an IP literal," not the anomaly detector.

**Stop here.** Document the decision in the Method Justification and exit the phase. The rule belongs in your detection-engineering pipeline, not your analytics pipeline.

### If No → Tier 2: Data-Driven Detection

The detection depends on patterns derived from observed data - what is normal in this environment, what is rare, what deviates from a baseline. You cannot specify the rule from first principles because you do not yet know what the data looks like.

Enter the escalation ladder at **Step 1** and only move up when the current step demonstrably cannot solve the problem.

---

## The Tier 2 Escalation Ladder

You start at Step 1. To move to Step 2, you must justify why Step 1 cannot work. To move to Step 3, you must justify why Step 2 cannot work. And so on.

| Step | Name | Methods | Escalate When |
|------|------|---------|---------------|
| **1** | **Counting & Frequency** | Stack counting, least-frequency-of-occurrence (LFO), long-tail analysis, rarity scoring, top-N analysis | Frequency alone cannot distinguish malicious from benign. Too many false positives at any tractable threshold. |
| **2** | **Statistical Baselines** | Z-scores, moving averages, percentile thresholds, periodicity (FFT, autocorrelation), entropy with static cutoffs, simple ratio-based metrics | The signal is multi-dimensional. No single feature's baseline captures the behavior - the behavior is only visible in the interaction of several features. |
| **3** | **Multi-Dimensional Anomaly Detection** | Isolation Forest, DBSCAN, clustering, peer-group comparison across multiple features, autoencoders for reconstruction error | You have labeled examples of the target behavior **that are realistic for your environment**, and supervised methods can demonstrably outperform unsupervised ones on those labels. |
| **4** | **Supervised Models** | Random Forest, gradient boosting, neural networks, any classifier trained on labeled data | This is the top of the ladder. It requires the strongest justification, real labeled data, and the full model management pipeline (training, evaluation, drift monitoring, retraining). |

### Step 1: Counting & Frequency

**What this looks like in practice:** "Show me every domain queried fewer than 5 times across the entire enterprise in the last 30 days." "Show me processes that have only ever been seen on one host." "Rank these source IPs by how rare their destination ASNs are."

**Why this is the default starting point:** Counting is cheap to compute, easy to explain, easy to tune, and surprisingly effective. A huge amount of malicious activity is rare by construction - attacker infrastructure is unique, attacker tools are uncommon, lateral movement paths are unusual. Counting catches a lot of that without any modeling at all.

**When to escalate to Step 2:** When rarity alone produces too much noise. The long tail is full of benign-but-rare things - one-off software updates, niche internal tools, contractor laptops with strange installs. If you cannot find a frequency threshold that separates real signal from benign rarity, the problem needs more context than counting can provide.

### Step 2: Statistical Baselines

**What this looks like in practice:** "Alert when this user's authentication failure count exceeds their 30-day p99." "Alert when DNS query entropy for a host exceeds 4.5 bits and query volume is in the top decile for the population." "Detect periodicity in beaconing intervals using autocorrelation."

**Why this is Step 2:** You're still working with simple, interpretable statistics - just applied to a feature that varies over time or across a population. Each baseline is single-dimensional. An analyst can still look at the alert and understand exactly what tripped it.

**When to escalate to Step 3:** When the behavior you're trying to detect only emerges in the interaction of multiple features. If a host is only suspicious when it has *both* unusual query entropy *and* unusual destination diversity *and* unusual timing - and any single one of those is benign on its own - then you're past what one-dimensional baselines can capture.

### Step 3: Multi-Dimensional Anomaly Detection

**What this looks like in practice:** "Cluster hosts by their daily DNS behavior across 12 features and flag hosts that don't fit any cluster." "Compare each user's auth pattern to their peer group of users in the same role, using Isolation Forest to score deviation."

**Why this requires more justification:** Multi-dimensional methods are harder to explain, harder to tune, harder to debug, and harder to give analysts confidence in. "The model said it's anomalous" is not an investigative starting point - you have to engineer the output to expose *why* something was flagged. That work is real and is a cost you're now paying.

**When to escalate to Step 4:** When you have actual labeled data - real positive examples from *your environment*, not synthetic data, not examples from a paper, not what you think positives should look like - and you can show that a supervised model performs measurably better on a held-out set than your unsupervised approach. Without that, do not escalate. Supervised methods trained on bad labels will give you confident wrong answers.

### Step 4: Supervised Models

**What this looks like in practice:** A classifier trained on labeled malicious vs. benign examples to score new observations. Gradient boosting on engineered features, a fine-tuned transformer, a neural network on raw bytes - anything that requires a labeled training set.

**Why this is the top of the ladder:** Everything that comes with supervised learning comes with it here. You need labeled data, and you need it from your environment. You need a training pipeline, an evaluation pipeline, and a way to detect drift. You need a retraining cadence. You need a way to explain individual predictions to analysts. You need to know what happens when the model is wrong, and you need a path to fix it. None of that is impossible, but all of it is expensive, and you should only pay for it when nothing simpler works.

**There is no Step 5.** If supervised methods aren't working, the answer is not to reach for something more exotic. The answer is to revisit the use case, the data, or the labels. Most "we need a more powerful model" problems are actually data problems in disguise.

---

## How to Use This Guide

When filling out a Method Justification for a specific use case:

1. **Answer the gate question.** Be honest. If you can specify the logic, say so and write the rule.
2. **If you enter Tier 2, start at Step 1.** Document why Step 1 is or isn't sufficient.
3. **If you escalate, document what made the lower step insufficient.** Specifically - not "it didn't work well" but "at threshold X we got Y false positives because Z."
4. **Stop at the lowest step that can plausibly work.** Not the lowest step that's theoretically optimal - the lowest step that gets the job done at acceptable cost.
5. **Record the decision and the reasoning together.** Future-you (or your replacement) needs both.

The output of running this gate is the Method Justification artifact, which is the formal record of the decision and the input to Phase 03.
