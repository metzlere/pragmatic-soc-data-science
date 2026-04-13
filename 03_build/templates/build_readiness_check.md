# Build Readiness Check

> A short pre-build go/no-go check for one analytic. Run this *before* writing the analytic design doc, not after. The point is to catch missing prerequisites - data, scaffold, validation plan, failure-mode thinking - while it is still cheap to fix them. This is not a design document. If you find yourself wanting to write design content here, stop and write the `analytic_design_doc.md` instead.

## Summary

| Field | Value |
|-------|-------|
| **Analytic Name** | _Working name for the analytic_ |
| **Use Case** | _Reference the corresponding `use_case_proposal.md`_ |
| **Method Justification** | _Reference the corresponding `method_justification.md` from Phase 02_ |
| **Author** | _Who ran the readiness check_ |
| **Date** | _YYYY-MM-DD_ |
| **Decision** | _Go / No-go / Conditional go_ |

## Readiness checklist

For each item, mark Yes / No / Partial. A No or Partial in any row is not automatically a No-go, but the overall decision must explicitly account for it.

| Item | Status | Evidence / Notes |
|------|--------|------------------|
| **Method justification approved** | _Yes / No_ | _Phase 02 artifact exists, is signed off, and matches the analytic being built_ |
| **Required data sources available** | _Yes / No / Partial_ | _Each source from the method justification is in the data source inventory and accessible_ |
| **Required data quality acceptable** | _Yes / No / Partial_ | _Retention, latency, completeness, and parsing meet the analytic's needs_ |
| **Required features defined** | _Yes / No / Partial_ | _Each feature is in the feature catalog or has a clear derivation plan_ |
| **Output destination known** | _Yes / No_ | _Where alerts or scores will land - SIEM, ticketing, dashboard, hunt queue_ |
| **Enrichment plan exists** | _Yes / No / Partial_ | _What context (ASN, geo, process, user) is added so an analyst can act on the output_ |
| **Validation plan exists** | _Yes / No / Partial_ | _A plan for `validation_plan.md` exists, even if not yet written_ |
| **Standard scaffold available** | _Yes / No_ | _The team's `standard_analytic_project_structure/` covers this analytic type_ |
| **Failure modes thought through** | _Yes / No / Partial_ | _The author can name at least three things that would cause this analytic to break or degrade_ |
| **Phase 04 owner identified** | _Yes / No_ | _Someone is named who will run the keep/kill review when this is in production_ |

## Risks identified during the check

_Things the readiness check surfaced that the build phase will need to handle. These are not blockers (those go in Conditions below) - they are known risks the author is going ahead with eyes open._

- _example: Data source X has unverified retention; build will assume 30 days and the validation plan must check this empirically before production deployment._

## Decision

| Field | Value |
|-------|-------|
| **Decision** | _Go / No-go / Conditional go_ |
| **Rationale** | _One paragraph tied to the checklist above_ |
| **Conditions** (if Conditional go) | _Specific items that must be resolved before production deployment, with owners_ |
| **Blockers** (if No-go) | _What must be true before this readiness check can be re-run_ |

## Approval

| Field | Value |
|-------|-------|
| **Approver** | _Someone other than the author_ |
| **Date Approved** | _YYYY-MM-DD_ |

---

**Next step:** If Go or Conditional Go, proceed to Phase 03 build (start with `analytic_design_doc.md`). If No-go, resolve the listed blockers and re-run this check.
