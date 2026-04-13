# Sunset Protocol

> This is a team-level SOP, not a per-analytic artifact. It defines the criteria and process for retiring a detection that is no longer earning its place in the SOC. Write it once, apply it consistently, and update it when your team's circumstances change.
>
> The reason this exists is that analytics tend to accumulate. Nobody wants to be the person who turns something off, because what if it catches something next week? But an analytic that produces noise, burns analyst time, and has not surfaced meaningful activity in months is not "coverage." It is a cost. This protocol gives the team a structured way to make that call and follow through on it.

## Sunset Criteria

An analytic should be considered for retirement when any of the following are true. These are triggers for a conversation, not automatic kill switches. The decision review is where the actual keep/kill call gets made.

### Signal Degradation

- The true positive rate has dropped below an acceptable floor and tuning has not recovered it.
- Alert volume has grown beyond what analysts can realistically process, and repeated tuning has not brought it under control.
- The analytic has not surfaced a single alert that led to an investigation or meaningful finding in _[team-defined period, e.g., 90 days]_.

### Analyst Burden

- Analysts consistently report that triage time per alert is disproportionate to the value of the findings.
- The analytic's alerts are routinely deprioritized, ignored, or bulk-closed without review.
- Feedback from the watch floor indicates that the analytic is actively eroding trust in data-driven detections.

### Environmental Drift

- A data source the analytic depends on has been deprecated, degraded, or replaced with something incompatible.
- The population or network architecture has changed enough that the analytic's assumptions no longer hold.
- The threat or behavior the analytic was designed to detect is no longer relevant to the mission.

### Superseded Capability

- A vendor tool, a rule-based detection, or a simpler analytic now covers the same behavior with equal or better performance.
- The analytic was originally built to fill a gap that no longer exists.

### Sustained Maintenance Cost

- The analytic requires frequent manual intervention to keep running (broken pipelines, data format changes, constant retraining).
- The engineering cost of maintaining the analytic outweighs the detection value it provides.

---

## Sunset Process

When a decision review results in a "Kill" verdict, follow these steps. The goal is to retire the analytic cleanly without losing the institutional knowledge it represents.

### 1. Set a retirement date

Pick a specific date the analytic stops running. Announce it to the team. Do not leave it vague. "We'll turn it off eventually" means it never gets turned off.

### 2. Notify consumers

Tell everyone who receives the analytic's output that it is going away and when. If the output feeds a dashboard, enrichment pipeline, or downstream process, coordinate the removal. Do not surprise anyone.

### 3. Archive the artifacts

Move the analytic's documentation to an archive location. This includes:

- The design doc
- The analytic profile
- The validation plan
- The performance scorecards
- The tuning log
- The decision review(s) that led to the retirement

The code should remain in version control. Tag or branch it so it can be found later if needed, but remove it from the active production path.

### 4. Record the rationale

Write a brief summary of why the analytic was retired, referencing the final decision review. This goes in the archive alongside the other artifacts. The summary should be self-contained enough that someone who finds it a year from now can understand the decision without reading every scorecard.

### 5. Turn it off

Disable the analytic on the retirement date. Remove it from scheduling, alerting, and any dashboards. Confirm that it is no longer producing output.

### 6. Post-retirement check

After one review cycle (e.g., 30 days), confirm that nothing downstream broke and that no one is still expecting output from the retired analytic. If something did break, that means a dependency was missed in step 2. Fix it and update the protocol.

---

## Roles

| Role | Responsibility |
|------|---------------|
| **Analytic owner** | Proposes retirement through the decision review. Executes the sunset process. |
| **SOC leadership or detection engineering lead** | Approves the kill decision. Signs the decision review. |
| **Watch floor / consumers** | Notified of the retirement. Confirms no untracked dependencies. |

---

## A note on "reducing role" vs. "killing"

Not every analytic that fails as a direct alerting tool needs to be killed entirely. Some analytics produce useful signal that is better consumed as hunt input, enrichment, or contextual scoring rather than a standalone alert stream. The decision review includes a "Reduce role" option for exactly this case. If the analytic has value but not as an alert, consider downgrading it before retiring it completely. The sunset protocol only applies to a full "Kill" decision.

---

**Next step:** Reference this protocol in any decision review that results in a Kill verdict. The decision review documents the why. This protocol documents the how.
