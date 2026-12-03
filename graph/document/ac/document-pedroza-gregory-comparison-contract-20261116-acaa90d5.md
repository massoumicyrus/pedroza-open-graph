# Pedroza and Gregory discretionary-treatment comparison contract

`document:pedroza-gregory-comparison-contract-20261116` · type `document` · [JSON](document-pedroza-gregory-comparison-contract-20261116-acaa90d5.json)

## Record

- **id**: document:pedroza-gregory-comparison-contract-20261116
- **type**: document
- **title**: Pedroza and Gregory discretionary-treatment comparison contract
- **text**: 

```
This document specifies source-linked comparisons using existing canonical graph objects. It is an analysis contract and query guide, not a claim that a new statistical calculation service exists. Current countywide preferential-treatment comparisons are not estimable from the acquired legislative metadata and four P21-00286 source documents. Missing lifecycle records and a supported countywide comparison population remain open tasks.
```

- **as_of_local_date**: 2026-11-16
- **comparison_scope**: countywide_preferential_treatment
- **comparison_status**: not_estimable
- **contract**: 

```json
{
 "acceptance_tests": [
  {
   "expected": "Re-importing a source record or adding another hearing reference does not increase independent case count.",
   "id": "case_deduplication"
  },
  {
   "expected": "Unknown source coverage remains unknown and is excluded or explicitly analyzed, not classed as unconnected.",
   "id": "unknown_relationship_is_not_control"
  },
  {
   "expected": "Meeting date after cutoff does not generate an observed completed decision.",
   "id": "future_scheduled_is_not_outcome"
  },
  {
   "expected": "Unavailable enforcement history returns null and coverage gap.",
   "id": "missing_enforcement_is_not_zero"
  },
  {
   "expected": "Unmatched vote references remain queryable evidence with unresolved item links.",
   "id": "orphan_vote_preserved"
  },
  {
   "expected": "Different category, stage or decision authority requires justified stratification or not_estimable.",
   "id": "incompatible_cohorts_rejected"
  },
  {
   "expected": "A relationship first documented after decision is not asserted to predate it.",
   "id": "relationship_timing"
  },
  {
   "expected": "Amendment or appeal does not overwrite original application disposition or count as a duplicate original.",
   "id": "stage_identity"
  },
  {
   "expected": "No defensible matched population returns not_estimable, not an anomaly ranking.",
   "id": "common_support"
  },
  {
   "expected": "Every computed metric returns exact case IDs and evidence for each input and exclusion.",
   "id": "source_drilldown"
  },
  {
   "expected": "Task, contract, quality report and coverage task reach one another through the same canonical edges.",
   "id": "reciprocal_traversal"
  },
  {
   "expected": "P21-00286 withdrawal is never emitted as a 42-day approval.",
   "id": "withdrawal_not_approval"
  }
 ],
 "cohort_criteria": [
  "same jurisdiction and applicable rules",
  "same decision category and stage",
  "same decision authority",
  "filing year and material policy period",
  "project size and complexity",
  "initial completeness",
  "environmental review type and requirements",
  "applicant-requested changes",
  "statutory deadlines and documented extensions",
  "applicant-caused, agency-caused, mutual and unknown delay attribution"
 ],
 "cohort_rules": [
  "Define the eligible population from case inventories before selecting favorable or unfavorable outcomes.",
  "Separate permit, procurement, enforcement, appeal and legislative cohorts.",
  "Report common support and covariate balance; return not_estimable if a defensible comparison cannot be formed.",
  "Use justified pre-decision characteristics for adjustment. Do not automatically adjust away subsequent revision requests, altered recommendations or expedition that may form part of the mechanism under study.",
  "Account for repeat applicants and shared projects when estimating uncertainty; do not treat their outcomes as independent by default.",
  "Document alternative lawful explanations and sensitivity to missing data. Adjusted association is not a causal or misconduct finding."
 ],
 "date_rules": [
  "Preserve source-reported event date/time, timezone and precision, plus separate observation timestamp.",
  "Keep signature, transmittal, receipt, submission, completeness determination, hearing, vote, written decision, effective date, upload and portal index dates distinct.",
  "Preserve recorded versus inferred dates and source conflicts. Negative durations are date_conflict, not silently reordered.",
  "Calendar days are the default. Business-day calculations require an explicit calendar and rule version.",
  "Legistar MatterIntroDate, MatterAgendaDate and MatterPassedDate cannot stand in for permit submission, completeness or approval without source evidence and validated field semantics."
 ],
 "existing_operations": {
  "canvas": {
   "method": "GET",
   "path": "/graph/canvas?root=task%3Apedroza-gregory-discretionary-comparison"
  },
  "mcp": {
   "args": {
    "graph": "pedroza",
    "id": "document:pedroza-gregory-comparison-contract-20261116",
    "op": "object"
   },
   "tool": "GRAPH"
  },
  "public_read": {
   "method": "GET",
   "path": "/graph/object.json?id={URL-encoded ID}&depth=1"
  },
  "query": {
   "body": {
    "graph": "pedroza",
    "id": "document:pedroza-gregory-comparison-contract-20261116"
   },
   "method": "POST",
   "note": "Selectors return existing objects and stored result fields; this does not register a new calculation endpoint.",
   "path": "/api/jarticles/query"
  },
  "read": {
   "method": "GET",
   "note": "Returns current canonical object and hash; authenticated edit requires current If-Match.",
   "path": "/api/graph/objects/{URL-encoded ID}"
  },
  "traverse": {
   "body": {
    "depth": 2,
    "direction": "both",
    "id": "task:pedroza-gregory-discretionary-comparison",
    "include_evidence": true,
    "limit": 200
   },
   "method": "POST",
   "path": "/api/graph/walk"
  }
 },
 "identity_rules": [
  "Reuse existing canonical entities and source IDs; do not merge namesakes.",
  "Keep original source observations distinct from resolved case and entity identities.",
  "Count a case once per defined stage; count applicants separately from cases.",
  "Relate ownership, employment, contributions, votes, recusals and official intervention only when supported by dated evidence."
 ],
 "method_sources": [
  {
   "url": "https://webapi.legistar.com/Help/Api/GET-v1-Client-Matters",
   "use": "Official field inventory; field names alone do not validate permit-lifecycle semantics."
  },
  {
   "url": "https://www.itl.nist.gov/div898/handbook/apr/section1/apr131.htm",
   "use": "Censoring concepts."
  },
  {
   "url": "https://pubmed.ncbi.nlm.nih.gov/26858290/",
   "use": "Austin, Lee and Fine 2016 competing-risk methodology; approval competing dispositions must not be naively treated as independent censoring."
  }
 ],
 "metric_rules": [
  {
   "formula": "calendar_date(completeness_determination) - calendar_date(submission)",
   "invalid": "Missing date => null; negative => date_conflict.",
   "name": "submission_to_completeness_days",
   "requires": "Source-supported submission and actual completeness determination at the same case stage; a deficiency letter is not a completeness determination."
  },
  {
   "formula": "calendar_date(final_decision) - calendar_date(completeness_determination)",
   "name": "completeness_to_final_decision_days",
   "requires": "Both dates and a sourced disposition. Publish separately by approval, denial, withdrawal or other final outcome; do not call every disposition approval."
  },
  {
   "formula": "median and selected quantiles of approval_date - submission_date for verified approved cases within the defined cohort",
   "name": "approval_time_distribution",
   "requires": "Label conditional on observed approval. Also show all pending, denied, withdrawn, unknown and excluded cases; this conditional median alone does not estimate the whole cohort's treatment."
  },
  {
   "formula": "Aalen-Johansen cumulative incidence for approval with denial/withdrawal as competing events where adequate longitudinal data supports estimation; with complete fixed-horizon follow-up, approved_by_horizon / eligible_cases",
   "name": "approval_probability_by_horizon",
   "requires": "Fixed filing cohort, adequate observation and explicit competing outcomes; do not use 1 - Kaplan-Meier after censoring competing dispositions as if they could later be approved at this stage."
  },
  {
   "formula": "count of each sourced disposition by horizon / eligible cases at that horizon",
   "name": "disposition_rates",
   "requires": "Report unknown/short-follow-up separately. Missing outcomes do not disappear from denominators."
  },
  {
   "formula": "comparator_approval_median_days / target_approval_median_days",
   "name": "approval_speed_multiple",
   "requires": "Same defensible cohort definition and positive target median. Undefined when target median is zero or either median is unavailable; never report infinite advantage."
  },
  {
   "formula": "count of distinct source-supported revision-request cycles per application stage",
   "name": "revision_cycles",
   "requires": "Deduplicate letters, versions and bullet points; one letter with many requests is not automatically many cycles."
  },
  {
   "formula": "count of distinct continuance events by applicant/agency/mutual/unknown attribution",
   "name": "administrative_continuances",
   "requires": "One source-linked event per actual continuance; state the attribution evidence."
  },
  {
   "formula": "approved qualifying exceptions / eligible or requested exceptions, with denominator definition; sum documented values without double-counting",
   "name": "exception_frequency_and_value",
   "requires": "Exception type, request and outcome evidence. Do not invent monetary values."
  },
  {
   "formula": "source-supported enforcement events / defined comparable exposure (for example inspected permits or permit-years)",
   "name": "enforcement_frequency_and_severity",
   "requires": "Comparable inspection opportunity, risk, follow-up and severity definitions; disclose missing inspections and case closure coverage."
  },
  {
   "formula": "paired source-supported original assessment minus final assessed penalty; reduction_fraction = difference / original assessment if original > 0",
   "name": "penalty_reductions_and_waivers",
   "requires": "Keep proposed, assessed, adjudicated, settled and paid amounts distinct; do not compare unlike amounts."
  },
  {
   "formula": "count of defined appeal successes / comparable eligible appeals with adequate outcome observation",
   "name": "appeal_outcome_rate",
   "requires": "Same stage and success definition; partial relief, remand, dismissal and reversal are distinct."
  },
  {
   "formula": "count of approved amendments and change in authorized units for same case and comparable operating limits",
   "name": "permit_amendments_and_expansions",
   "requires": "Source-supported baseline, amended limit, units and effective date. Do not mix production, visitors and events."
  },
  {
   "formula": "final decisions departing from a documented current staff recommendation / decisions with both comparable recommendation and final outcome",
   "name": "staff_recommendation_override_rate",
   "requires": "Match same scope and version. Report missing recommendations and changes preceding the final vote."
  },
  {
   "formula": "communication_timestamp - sourced_decision_or_status_timestamp",
   "name": "communication_timing",
   "requires": "Source-supported timestamps, participants and subject linkage. Timing alone does not establish intervention or influence."
  }
 ],
 "missingness_and_censoring": [
  "Use null plus reason for missing or unusable values. Zero requires a supported measured zero.",
  "Exclude future scheduled meetings from completed-outcome metrics.",
  "A pending case is right-censored only at a justified last-observation date or extraction cutoff; disclose follow-up coverage.",
  "Denial and withdrawal are competing dispositions for approval, not ordinary censoring.",
  "Use a fixed filing cohort and explicit follow-up horizon for disposition rates. Report unknown outcomes and short follow-up.",
  "An incomplete archive or missing search result is a coverage gap, not a nonexistent case.",
  "No observed enforcement is not proof of no violation; record inspection and follow-up coverage.",
  "Interval or uncertain dates require explicit bounds or exclusion with reason; do not invent exact timestamps."
 ],
 "not_estimable_return": {
  "coverage_gap_ref": "task:pedroza-gregory-lifecycle-comparison-data-gap",
  "estimate": null,
  "misconduct_finding": null,
  "missing_is_zero": false,
  "quality_report_ref": "document:pedroza-gregory-comparison-data-quality-20261116",
  "reason": "A verified case lifecycle cohort with defensible comparison applicants and required completeness, scale, review, delay and disposition fields has not been assembled.",
  "status": "not_estimable"
 },
 "query_inputs": [
  "canonical root ID",
  "jurisdiction",
  "decision category and stage",
  "filing-cohort start and end",
  "observation cutoff",
  "outcome definition",
  "relationship definition and effective date",
  "cohort inclusion criteria",
  "cohort exclusions and reasons"
 ],
 "relationship_groups": [
  {
   "definition": "A defined source-supported relationship effective before the decision or intervention under study.",
   "group": "documented_prior_relationship"
  },
  {
   "definition": "No defined relationship observed within explicit source, custodian and time coverage; this is not proof no relationship exists.",
   "group": "no_documented_relationship_within_searched_sources"
  },
  {
   "definition": "Insufficient relationship-source coverage; do not silently put this group in the comparison group.",
   "group": "unknown_relationship_coverage"
  }
 ],
 "required_metric_output": [
  "definition and units",
  "numerator and denominator",
  "case count and distinct-applicant count",
  "period and observation cutoff",
  "included canonical case IDs",
  "excluded case IDs and reasons",
  "source coverage and unavailable categories",
  "missing fields and date conflicts",
  "censored cases and competing dispositions",
  "cohort criteria and balance/common support",
  "estimate and uncertainty or not_estimable",
  "source IDs for each input",
  "alternative explanations and sensitivity limits",
  "remaining original records needed"
 ],
 "result_classes": [
  "documented financial conflict",
  "documented personal or professional relationship",
  "descriptive outcome difference",
  "adjusted statistical anomaly",
  "documented procedural irregularity",
  "unverified allegation",
  "confirmed investigative or judicial finding"
 ],
 "scope": "Compare documented government application outcomes and alternative explanations. Do not infer participation from officeholding, wealth from donations, corruption from relationship overlap, or misconduct from an unadjusted difference.",
 "unit": "One source-identified application or proceeding and one explicitly defined decision stage. Reuse canonical source IDs. An application, legislative matter, agenda occurrence, amendment, appeal, inspection and enforcement case remain distinct. Agenda headers, repeated hearings and bundled matters are not independent application outcomes.",
 "verification_scope": "Stored contract and graph traversal can be tested through the existing APIs. Arithmetic and eligibility checks are separate from a deployed statistical engine and from exhaustive real-data cohort validation."
}
```

- **created_at**: 2026-11-16T11:29:04.767Z
- **document_role**: comparison_contract
- **provenance**: 

```json
[
 {
  "locator": "Owner-approved discretionary economic advantage investigation requirements",
  "source_id": "task:pedroza-gregory-discretionary-comparison"
 },
 {
  "locator": "Observed corpus quality and coverage findings",
  "source_id": "document:pedroza-gregory-comparison-data-quality-20261116"
 }
]
```

- **relations**: 

```json
[
 {
  "evidence": "Owner-requested comparison contract",
  "relation": "about",
  "to": "task:pedroza-gregory-discretionary-comparison"
 },
 {
  "evidence": "Existing approved graph",
  "relation": "in_case",
  "to": "pedroza-graph"
 }
]
```

- **timezone**: America/Los_Angeles
- **version**: `1`
- **visibility**: public

## Links out (this → other)

**about** (2)

- [Pedroza and Gregory discretionary economic advantage comparison](../../task/task-pedroza-gregory-discretionary-comparison-bd095afa.md) `task:pedroza-gregory-discretionary-comparison`
- [Acquire and reconcile actual case lifecycle records and the countywide comparison population](../../task/task-pedroza-gregory-lifecycle-comparison-data-gap-390bddc9.md) `task:pedroza-gregory-lifecycle-comparison-data-gap`

**in_case** (1)

- [Pedroza / Pedroxa investigation — Murray and Pedroza, canonical evidence and source graph](../../graph/pedroza-graph-4dca0885.md) `pedroza-graph`

**sourced_from** (1)

- [Pedroza and Gregory comparison: verified source quality and coverage limits](../cd/document-pedroza-gregory-comparison-data-quality-20261116-cd9bd2a1.md) `document:pedroza-gregory-comparison-data-quality-20261116`


## Links in (other → this)

**about** (7)

- [Napa investigation — complete delivery register and remaining evidence requirements](../bc/document-napa-investigation-delivery-20261116-bc940b6c.md) `document:napa-investigation-delivery-20261116`
- [Pedroza and Gregory comparison: verified source quality and coverage limits](../cd/document-pedroza-gregory-comparison-data-quality-20261116-cd9bd2a1.md) `document:pedroza-gregory-comparison-data-quality-20261116`
- [Pedroza requests, statuses, returns and object graph explanation](../52/document-pedroza-request-register-2026-11-15-52c04556.md) `document:pedroza-request-register-2026-11-15`
- [Pedroza / Pedroxa investigation — Murray and Pedroza, canonical evidence and source graph](../../graph/pedroza-graph-4dca0885.md) `pedroza-graph`
- [Napa County historical decision inventory and adversarial records audit](../../task/task-napa-countywide-records-acquisition-2026-11-16-faee2f8f.md) `task:napa-countywide-records-acquisition-2026-11-16`
- [Pedroza and Gregory discretionary economic advantage comparison](../../task/task-pedroza-gregory-discretionary-comparison-bd095afa.md) `task:pedroza-gregory-discretionary-comparison`
- [Acquire and reconcile actual case lifecycle records and the countywide comparison population](../../task/task-pedroza-gregory-lifecycle-comparison-data-gap-390bddc9.md) `task:pedroza-gregory-lifecycle-comparison-data-gap`

**related_to** (2)

- [Napa countywide records acquisition:48-category coverage matrix](../17/document-napa-countywide-coverage-matrix-20261116-17ad103b.md) `document:napa-countywide-coverage-matrix-20261116`
- [Napa precise residual acquisition supplements — submitted and unsent](../2d/document-napa-countywide-unsent-gap-supplements-20261116-2db70721.md) `document:napa-countywide-unsent-gap-supplements-20261116`


## Edit history

- 2026-11-16T11:31:28.785Z edit: Link existing comparison contract, quality report and lifecycle coverage task through shared canonical relations.
