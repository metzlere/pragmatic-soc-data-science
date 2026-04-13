# Phase 04: Evaluate - Feedback, Tuning, and Decision

You built and deployed an analytic. Phase 04 is where you find out whether it's worth keeping.

The question is not "did the model run?" It is "is this analytic producing enough value at an acceptable operational cost to justify its continued existence?" That is a harder question, and it requires real data from real analysts who are looking at real alerts. If you do not build the feedback loop, you will never have the data to answer it, and your analytics will drift into irrelevance without anyone noticing until someone finally asks "what does this thing actually do for us?"

This phase is mandatory for any Tier 2 (data-driven) analytic. If a detection depends on patterns in observed data, it needs to be monitored, tuned, and periodically justified. Analytics that cannot take feedback and improve over time are not production-ready. They are experiments that happen to be running.

The output of this phase is a clear keep/kill decision for each analytic, backed by evidence, on a regular cadence.

---

## Artifacts

| Artifact | Template | Example |
|----------|----------|---------|
| Performance Scorecard | [`templates/performance_scorecard.md`](templates/performance_scorecard.md) | [`examples/performance_scorecard.md`](examples/performance_scorecard.md) |
| Tuning Log | [`templates/tuning_log.md`](templates/tuning_log.md) | [`examples/tuning_log.md`](examples/tuning_log.md) |
| Decision Review | [`templates/decision_review.md`](templates/decision_review.md) | [`examples/decision_review.md`](examples/decision_review.md) |
| Sunset Protocol | [`templates/sunset_protocol.md`](templates/sunset_protocol.md) | _(team-level SOP, not per-analytic)_ |

The Performance Scorecard is filled out on a regular cadence per analytic. The Tuning Log is a running record of every change to the analytic's configuration. The Decision Review is the formal keep/kill decision. The Sunset Protocol is a team-level SOP that defines how to retire an analytic cleanly.

---

## How to Work Through This Phase

This is not sequential the way the earlier phases are. It is a loop. You collect feedback, you look at the data, you tune, you measure, and you decide. Then you do it again next quarter. The cadence depends on your team and your analytic. A new analytic that was just deployed might deserve monthly reviews. A mature analytic that has been stable for a year might only need quarterly reviews or less.

### Step 1: Collect Analyst Feedback

This is the foundation of everything else in this phase. If analysts are not recording structured feedback on analytic outputs, you have no data to tune with, no data to score with, and no data to make a keep/kill decision with.

For each alert reviewed, capture two things:

- **Outcome** - one of:
  - **True positive**: genuinely suspicious or malicious behavior worth investigating. This could also be confirmed misconfigurations that aren't necessarily malicious.
  - **False positive**: the detection logic fired incorrectly or on data that does not match the intended behavior.
  - **Expected benign**: the detection logic fired correctly (the behavior is real) but the behavior is known to be benign in this environment.
  - **Needs context**: the analyst cannot make a call without additional information that is not in the alert.
  - **Inconclusive**: reviewed but no determination could be made.
- **Note** - one sentence on why. "Known backup process that runs nightly" is useful. "Looks fine" is not.

That is it. The `alert_id`, `analytic_name`, `analyst`, and `timestamp` should come from whatever system the analyst is already working in. Maybe SOAR, SIEM, a column in a spreadsheet, a comment on a ticket. Do not make the analyst type metadata that the system already knows.

Here is what a few entries might look like in practice:

| Alert ID | Outcome | Note |
|----------|---------|------|
| dns-tun-20260418-winfin2841 | True positive | 11k unique subdomains under a 3-day-old domain, 92% NXDOMAIN. Escalated. |
| dns-tun-20260419-lindev0917 | Expected benign | New CDN vendor onboarded last week. High subdomain cardinality is expected. Allowlist candidate. |
| dns-tun-20260420-winsales3310 | False positive | Internal asset management tool encodes inventory data in DNS TXT lookups. Third time this has fired. |
| dns-tun-20260422-linhr0455 | Needs context | High-entropy queries to unknown domain. Host owner listed as 'Unknown' in CMDB. Need EDR process context. |
| dns-tun-20260423-wineng1122 | True positive | Engineering workstation beaconing to dynamic DNS domain. Pattern consistent with known RAT family. |
| dns-tun-20260425-winfin2900 | Expected benign | Cloud backup agent encodes file checksums in subdomain strings. Confirmed with IT ops. Allowlist candidate. |

The hardest part of this step is not deciding what to collect. It is getting analysts to actually fill it out. They are busy (if you're an analyst you already know this). A few things help:

- Make it easy. If possible, embed it where the analyst already works. If recording feedback requires opening a separate tool and navigating to a form, it will not happen consistently. Acknowledged that that is not always avoidable.
- Make it fast. An outcome and a note should take under 15 seconds.
- Make it matter. When an allowlist addition or threshold change traces directly back to analyst feedback, say so. People contribute to processes that visibly improve their work. They stop contributing to processes that feel like busywork.

Aim for a feedback rate of at least 70-80% of alerts reviewed. Below that, your scorecard data becomes unreliable and your decision reviews become guesswork.

### Step 2: Tune Noise Deliberately

**Artifact:** `tuning_log.md`

Every analytic produces noise. The question is whether you are reducing it systematically or just hoping it gets better on its own. Tuning should be driven by the feedback data, not just by intuition.

When analysts report that a specific pattern is expected benign, that is a signal to add an allowlist entry or a suppression rule. When a class of false positives keeps showing up, that is a signal to adjust a threshold, add a feature, or refine a filter. When a tuning change is made, log what changed, why, who made the decision, and what the impact was. The tuning log prevents the problem where nobody remembers why a threshold is set to a particular value, and nobody wants to touch it because they are afraid of breaking something.

A few principles for tuning:

- Tune from feedback, not from feelings. If there is no analyst feedback supporting a change, think carefully about whether the change is justified.
- Log everything. Every threshold change, every allowlist addition, every suppression rule. If it affects what gets flagged or what gets filtered, it goes in the log. This could be built in to the tuning mechanisms themselves (a new record added to a table in the allowlist).
- Measure the impact. After a tuning change, check whether it actually helped. Did volume drop? Did precision improve? Or did it just shift the noise to a different pattern? "Pending next review" is an acceptable answer in the impact column, but come back and fill it in.
- If the analytic is producing too much noise and repeated tuning is not fixing it, that is not a tuning problem. That is a signal that the method, the scope, or the assumptions might be wrong. Escalate it to the decision review.

### Step 3: Measure Operational Value

**Artifact:** `performance_scorecard.md`

The scorecard is where you put the numbers together and see what the analytic is actually doing. It tracks alert volume, outcome distribution, analyst burden, actionability, drift indicators, and trends over time.

A single scorecard is a snapshot. The value comes from comparing scorecards across review periods. Is the true positive rate improving? Is alert volume stable or growing? Is tuning actually reducing noise, or is new noise replacing the old noise? Are analysts spending more or less time per alert?

Some things to watch for in the scorecard:

- **High expected benign rate.** The analytic is detecting real behavior, but the behavior is not malicious. This is not the same as a false positive. It means the analytic works, but the environment contains a lot of benign activity that looks like the threat you are trying to detect. Allowlisting and suppression can help, but if the expected benign rate stays high after sustained tuning, the analytic might be scoped too broadly.
- **High unreviewed rate.** If a large share of alerts are going unreviewed, either volume is too high, the routing is wrong, or analysts have stopped trusting the output. All three are problems, and they require different solutions.
- **Declining actionability.** If analysts are increasingly saying the alert does not give them enough to work with, something has changed. Maybe an enrichment source degraded, maybe the population shifted, maybe a new class of alerts lacks the context that the original output had. Go back to the output schema.
- **Flat signal quality despite tuning.** If you are making tuning changes and the numbers are not moving, the tuning is not working or the problem is deeper than thresholds and allowlists can fix.

### Step 4: Check Analytic Health

There is no standalone artifact for this. Health indicators live in the scorecard.

Analytics can break quietly. A data source starts getting sampled and nobody notices. An enrichment pipeline goes stale and the lookup table stops updating. These don't produce an error but will degrade the analytic's coverage or accuracy.

Build monitoring where you can. A daily smoke check that asserts a minimum input row count is cheap and catches the most common failures. If you have enrichment dependencies, check that the lookup tables are current. If the analytic depends on a population filter, review the filter periodically against the actual population.

If you do not automate health checks, do them manually during every scorecard review. The "Drift and Health Indicators" section of the scorecard exists for this reason.

### Step 5: Make a Keep/Kill Decision

**Artifacts:** `decision_review.md`, `sunset_protocol.md`

This is the point of the entire phase. On a regular cadence, look at the scorecard, look at the tuning log, look at the analyst feedback, and make a call. The decision review template forces you to answer the question against the contract you set in Phase 02: is this analytic meeting the expectations you defined when you approved the method?

The possible outcomes are:

- **Keep** because it is providing clear value and the numbers support it.
- **Tune** because the concept is sound but the current implementation is noisy. Specify what changes are planned.
- **Reduce role** because the analytic is better suited to hunt input, enrichment, or contextual scoring than direct alerting.
- **Replace** with a simpler method because the complexity is not justified by the results.
- **Kill** because it is not working well enough to earn analyst attention. Follow the sunset protocol.

The decision must be tied to evidence, not to vibes. 

Every decision review must include a next review date, even for a "Keep" verdict. An analytic does not earn the right to exist indefinitely just because it passed one review. Conditions change and environments change.

If the decision is "Kill," follow the sunset protocol. It defines how to retire the analytic cleanly: set a date, notify consumers, archive the documentation, and turn it off.

---

## A Note on Getting Analysts to Participate

The entire feedback loop depends on analysts actually reviewing alerts and recording their judgments. If that does not happen, Phase 04 falls apart. You end up guessing whether the analytic is working, and guessing usually means assuming it is fine because nobody has complained loudly enough to force a conversation.

This is not a technology problem. It is a relationship problem. Data science teams that build analytics and then walk away will not get feedback. Data science teams that show analysts what the feedback changed, close the loop visibly, and tune based on what analysts report will get more feedback over time. The first few weeks after an analytic ships are critical. Be present. Ask the triage team what they are seeing. When they tell you something is noisy, fix it fast and tell them you fixed it. That builds the trust that makes the long-term feedback loop work.

---

## When Is This Phase Done?

It is not. This phase loops for as long as the analytic is in production. Each cycle should produce an updated scorecard and, on the review cadence, a decision review. The phase ends for a specific analytic only when the decision review results in a "Kill" verdict and the sunset protocol has been followed.