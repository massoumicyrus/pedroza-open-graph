# Acquire and reconcile actual case lifecycle records and the countywide comparison population

`task:pedroza-gregory-lifecycle-comparison-data-gap` · type `task` · [JSON](task-pedroza-gregory-lifecycle-comparison-data-gap-390bddc9.json)

## Record

- **id**: task:pedroza-gregory-lifecycle-comparison-data-gap
- **type**: task
- **title**: Acquire and reconcile actual case lifecycle records and the countywide comparison population
- **comparison_status**: not_estimable
- **completion_conditions**: 

```json
[
 "Actual lifecycle inventory and source semantics documented.",
 "Existing requests and productions crosswalked by custodian, category, system and date range.",
 "Case/source identities deduplicated without merging uncertain entities.",
 "Required covariates, missingness and follow-up enumerated.",
 "Every reported comparison reproduces from exact case IDs, source evidence and exclusions.",
 "No unsupported misconduct inference; unavailable comparisons remain not_estimable."
]
```

- **created_at**: 2026-11-16T11:31:25.605Z
- **custodian_record_needs**: 

```json
[
 {
  "agency": "Napa County",
  "custodian": "Planning, Building and Environmental Services records custodian",
  "date_scope": "Full relevant Pedroza and Gregory tenure periods, with earlier linked applications and later amendments/follow-up; establish source-supported dates before a formal request.",
  "record_categories": [
   "existing permit/application index",
   "existing application/status history exports",
   "existing data dictionaries",
   "case files and completeness determinations",
   "environmental review and project scope",
   "inspection and enforcement histories"
  ]
 },
 {
  "agency": "Napa County",
  "custodian": "Clerk of the Board and department with delegated decision authority",
  "date_scope": "Relevant tenure overlap and source-linked earlier/later case stages.",
  "record_categories": [
   "decision and delegated-authority registers",
   "staff recommendations and versions",
   "votes, recusals and minutes",
   "appeal and final disposition records"
  ]
 },
 {
  "agency": "Napa County",
  "custodian": "Public Works and Airport record custodians",
  "date_scope": "Source-supported relevant proceedings; separate procurement and lease comparison cohorts.",
  "record_categories": [
   "procurement and lease application inventories",
   "evaluation/scoring and negotiation records",
   "award or no-award dispositions",
   "amendments, payments and enforcement"
  ]
 },
 {
  "agency": "City of Napa and relevant municipal agencies",
  "custodian": "Owning planning, building, clerk, finance or procurement record custodian",
  "date_scope": "Relevant source-supported decision periods; do not pool different jurisdictions without justified stratification.",
  "record_categories": [
   "equivalent existing case inventories and lifecycle records for separate jurisdiction cohorts"
  ]
 }
]
```

- **delivery_status**: Two Zone One Board actions have vote evidence. Countywide application histories, comparator denominators and public source coverage still limit the comparison.
- **existing_source_limits**: 

```json
[
 "County legislative event snapshot starts 2021-04-15; it does not establish complete prior tenure coverage.",
 "Both supervisors have seven unmatched EventItem references in retained vote snapshots.",
 "All outcome metrics requiring missing lifecycle/denominator data remain not_estimable.",
 "Source-supported withdrawn P21-00286 is a case example, not a comparison population."
]
```

- **priority**: high
- **provenance**: 

```json
[
 {
  "locator": "Owner-requested countywide comparison population and lifecycle acquisition",
  "source_id": "task:pedroza-gregory-discretionary-comparison"
 },
 {
  "locator": "Verified missingness and invalid legislative date proxy",
  "source_id": "document:pedroza-gregory-comparison-data-quality-20261116"
 }
]
```

- **relations**: 

```json
[
 {
  "evidence": "Required evidence gap in requested comparison",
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

- **result_ids**: 

```json
[
 "fact:70992eb7e0ee0032",
 "fact:b142ec1652ff5445",
 "document:napa-productions-review-20261116"
]
```

- **spec**: 

```
Recover existing permit/application/proceeding inventories, lifecycle/status-history exports and associated data dictionaries for the County and relevant municipal custodians. Reconcile against prior requests and actual productions before proposing any submission. Cover comparison applicants without documented Pedroza/Gregory links as well as linked applicants. Preserve canonical source IDs, native bytes, timestamps and date semantics. Match each application to original case files and decisions. Required fields include submission and completeness determinations; revisions and timestamps; staff assignment/recommendation versions; project size/complexity; environmental review; applicant changes; deadlines/extensions; delay reasons and attribution; delegated authority; hearings and continuances; votes/recusals; approval, denial, withdrawal and modification; conditions; amendments; inspections and enforcement. Build a defensible fixed filing cohort with explicit follow-up. Do not use legislative metadata as a substitute for application lifecycle records. Track inaccessible fields, exclusions, redactions, fees and production gaps. A new request requires authorization after concrete unmet records needs and duplicate crosswalk are prepared. This task remains open until the comparison contract can be evaluated against actual source-linked cases and the remaining gaps are explicit.
```

- **state**: open
- **submissions_authorized**: `false`
- **visibility**: public

## Links out (this → other)

**about** (2)

- [Pedroza and Gregory discretionary-treatment comparison contract](../document/ac/document-pedroza-gregory-comparison-contract-20261116-acaa90d5.md) `document:pedroza-gregory-comparison-contract-20261116`
- [Pedroza and Gregory discretionary economic advantage comparison](task-pedroza-gregory-discretionary-comparison-bd095afa.md) `task:pedroza-gregory-discretionary-comparison`

**in_case** (1)

- [Pedroza / Pedroxa investigation — Murray and Pedroza, canonical evidence and source graph](../graph/pedroza-graph-4dca0885.md) `pedroza-graph`

**sourced_from** (1)

- [Pedroza and Gregory comparison: verified source quality and coverage limits](../document/cd/document-pedroza-gregory-comparison-data-quality-20261116-cd9bd2a1.md) `document:pedroza-gregory-comparison-data-quality-20261116`


## Links in (other → this)

**about** (3)

- [Pedroza and Gregory discretionary-treatment comparison contract](../document/ac/document-pedroza-gregory-comparison-contract-20261116-acaa90d5.md) `document:pedroza-gregory-comparison-contract-20261116`
- [Pedroza and Gregory comparison: verified source quality and coverage limits](../document/cd/document-pedroza-gregory-comparison-data-quality-20261116-cd9bd2a1.md) `document:pedroza-gregory-comparison-data-quality-20261116`
- [Pedroza and Gregory discretionary economic advantage comparison](task-pedroza-gregory-discretionary-comparison-bd095afa.md) `task:pedroza-gregory-discretionary-comparison`

**related_to** (2)

- [Napa precise residual acquisition supplements — submitted and unsent](../document/2d/document-napa-countywide-unsent-gap-supplements-20261116-2db70721.md) `document:napa-countywide-unsent-gap-supplements-20261116`
- [Pedroza and Gregory discretionary economic advantage comparison](task-pedroza-gregory-discretionary-comparison-bd095afa.md) `task:pedroza-gregory-discretionary-comparison`


## Edit history

- 2026-11-16T11:31:32.671Z edit: Link existing comparison contract, quality report and lifecycle coverage task through shared canonical relations.
- 2026-11-21T02:23:00.048Z edit: November 20 reconciliation of the agency correspondence, retained source documents and current task evidence.
