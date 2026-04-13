# Tuning Log

> One log per analytic. Every change to thresholds, suppression rules, allowlists, feature weights, retraining inputs, or filtering logic gets recorded here. The purpose is to prevent mystery tuning. Six months from now, when someone asks why the score threshold is 0.78 instead of 0.83, the answer should be in this document.
>
> This log starts during Phase 03 validation and continues through the life of the analytic. The validation plan's tuning notes are the seed entries. Carry them forward when the analytic ships.

## Header

| Field | Value |
|-------|-------|
| **Analytic Name** | _Match the design doc_ |
| **Owner** | _Team or person responsible_ |
| **Created** | _Date the log was started (usually the date the analytic shipped)_ |
| **Last Updated** | _YYYY-MM-DD_ |

## Log

Record every tuning change. Include enough detail that someone who was not involved can understand what happened and why. If a change was reverted, log the revert as a separate entry with a reference to the original.

| Date | Author | Change | Reason | Source | Impact |
|------|--------|--------|--------|--------|--------|
| _YYYY-MM-DD_ | _Who made it_ | _What specifically changed_ | _Why it was changed_ | _What prompted the change (analyst feedback, scorecard review, incident, ad-hoc observation)_ | _What happened after the change (volume change, precision change, or "pending next review")_ |

### Guidance on what to log

**Always log:**
- Threshold changes (score thresholds, count minimums, percentile cutoffs)
- Allowlist additions or removals (specific entities or patterns added to known-good lists)
- Suppression rule changes (new suppressions, modified suppression logic, removed suppressions)
- Feature weight changes (if the analytic uses weighted scoring)
- Population filter changes (new exclusions, expanded or narrowed scope)
- Retraining decisions (for model-based analytics: when the model was retrained, on what data, and why)
- Configuration changes that affect detection behavior (window sizes, refresh cadence, output caps)
- Reverts (when a previous change was undone)

**Do not log:**
- Infrastructure changes that do not affect detection logic (server migration, library upgrades with no behavior change)
- Cosmetic changes to output formatting that do not affect what gets flagged

### Conventions

- One row per change. If you made three changes on the same day for related reasons, that is three rows with a shared rationale.
- Be specific in the "Change" column. "Adjusted threshold" is not enough. "Lowered score_threshold from 0.83 to 0.78" is.
- The "Impact" column can say "pending next review" if the effect has not been measured yet. But come back and fill it in once you know.

---

**Next step:** The tuning log feeds the performance scorecard and the decision review. Both artifacts will reference specific entries here when evaluating whether tuning is actually improving signal quality.
