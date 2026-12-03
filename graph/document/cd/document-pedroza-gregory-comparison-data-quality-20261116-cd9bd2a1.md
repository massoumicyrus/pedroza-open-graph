# Pedroza and Gregory comparison: verified source quality and coverage limits

`document:pedroza-gregory-comparison-data-quality-20261116` · type `document` · [JSON](document-pedroza-gregory-comparison-data-quality-20261116-cd9bd2a1.json)

## Record

- **id**: document:pedroza-gregory-comparison-data-quality-20261116
- **type**: document
- **title**: Pedroza and Gregory comparison: verified source quality and coverage limits
- **text**: 

```
The acquired Legistar inventories are legislative records, not a validated application cohort. Countywide preferential-treatment metrics cannot be estimated from these records alone. Legislative date anomalies, sparse outcome fields, unmatched vote references, scheduled future meetings and missing case lifecycle/denominator data remain explicit. One acquired PBES case, P21-00286, documents withdrawal; its observed intervals are not approval times.
```

- **api_verification**: 

```json
{
 "api_tests": [
  {
   "detail": {
    "id": "task:pedroza-gregory-discretionary-comparison",
    "status": 200,
    "type": "task"
   },
   "name": "canonical_read:task:pedroza-gregory-discretionary-comparison",
   "passed": true
  },
  {
   "detail": {
    "id": "document:pedroza-gregory-comparison-contract-20261116",
    "status": 200,
    "type": "document"
   },
   "name": "canonical_read:document:pedroza-gregory-comparison-contract-20261116",
   "passed": true
  },
  {
   "detail": {
    "id": "document:pedroza-gregory-comparison-data-quality-20261116",
    "status": 200,
    "type": "document"
   },
   "name": "canonical_read:document:pedroza-gregory-comparison-data-quality-20261116",
   "passed": true
  },
  {
   "detail": {
    "id": "task:pedroza-gregory-lifecycle-comparison-data-gap",
    "status": 200,
    "type": "task"
   },
   "name": "canonical_read:task:pedroza-gregory-lifecycle-comparison-data-gap",
   "passed": true
  },
  {
   "detail": "open",
   "name": "original_comparison_task_stays_open",
   "passed": true
  },
  {
   "detail": "open",
   "name": "coverage_task_stays_open",
   "passed": true
  },
  {
   "detail": {
    "contract_ref": "document:pedroza-gregory-comparison-contract-20261116",
    "coverage_gap_ref": "task:pedroza-gregory-lifecycle-comparison-data-gap",
    "estimate": null,
    "misconduct_finding": null,
    "quality_report_ref": "document:pedroza-gregory-comparison-data-quality-20261116",
    "reason": "Actual lifecycle data and a defensible comparison population remain incomplete.",
    "status": "not_estimable"
   },
   "name": "parent_not_estimable_null_estimate",
   "passed": true
  },
  {
   "detail": {
    "coverage_gap_ref": "task:pedroza-gregory-lifecycle-comparison-data-gap",
    "estimate": null,
    "misconduct_finding": null,
    "missing_is_zero": false,
    "quality_report_ref": "document:pedroza-gregory-comparison-data-quality-20261116",
    "reason": "A verified case lifecycle cohort with defensible comparison applicants and required completeness, scale, review, delay and disposition fields has not been assembled.",
    "status": "not_estimable"
   },
   "name": "contract_not_estimable_null_estimate",
   "passed": true
  },
  {
   "detail": {
    "coverage_gap_ref": "task:pedroza-gregory-lifecycle-comparison-data-gap",
    "estimate": null,
    "misconduct_finding": null,
    "reason": "No validated countywide lifecycle comparison population with required covariates and outcome observation.",
    "status": "not_estimable"
   },
   "name": "quality_not_estimable_null_estimate",
   "passed": true
  },
  {
   "detail": {
    "checks": [
     {
      "actual": {
       "status": "observed_interval",
       "value": 42
      },
      "expected": {
       "status": "observed_interval",
       "value": 42
      },
      "name": "withdrawal_request_42_calendar_days",
      "passed": true
     },
     {
      "actual": {
       "status": "observed_interval",
       "value": 43
      },
      "expected": {
       "status": "observed_interval",
       "value": 43
      },
      "name": "withdrawal_confirmation_43_calendar_days",
      "passed": true
     },
     {
      "actual": {
       "status": "not_an_approval",
       "value": null
      },
      "expected": {
       "status": "not_an_approval",
       "value": null
      },
      "name": "withdrawal_cannot_be_approval",
      "passed": true
     },
     {
      "actual": {
       "status": "missing_date",
       "value": null
      },
      "expected": {
       "status": "missing_date",
       "value": null
      },
      "name": "missing_date_is_null_not_zero",
      "passed": true
     },
     {
      "actual": {
       "status": "date_conflict",
       "value": null
      },
      "expected": {
       "status": "date_conflict",
       "value": null
      },
      "name": "negative_interval_is_conflict",
      "passed": true
     },
     {
      "actual": {
       "interval": {
        "status": "observed_interval",
        "value": 0
       },
       "multiple": {
        "status": "undefined_ratio",
        "value": null
       }
      },
      "expected": {
       "interval": {
        "status": "observed_interval",
        "value": 0
       },
       "multiple": {
        "status": "undefined_ratio",
        "value": null
       }
      },
      "name": "same_day_not_infinite_ratio",
      "passed": true
     }
    ],
    "passed": 6,
    "scope": "In-memory arithmetic and eligibility reference functions. These checks do not establish a deployed statistical calculation service.",
    "tested_at": "2026-11-16T11:30:56.933Z"
   },
   "name": "arithmetic_six_pass",
   "passed": true
  },
  {
   "detail": [
    "document:pedroza-gregory-comparison-contract-20261116",
    "document:pedroza-gregory-comparison-data-quality-20261116",
    "task:pedroza-gregory-lifecycle-comparison-data-gap"
   ],
   "name": "all_result_refs_canonical",
   "passed": true
  },
  {
   "detail": [
    {
     "calendar_days": 28,
     "from": "2021-10-21",
     "meaning": "reported submission to additional-information letter",
     "to": "2021-11-18"
    },
    {
     "calendar_days": 42,
     "from": "2021-10-21",
     "meaning": "reported submission to applicant withdrawal request",
     "to": "2021-12-02"
    },
    {
     "calendar_days": 43,
     "from": "2021-10-21",
     "meaning": "reported submission to County withdrawal confirmation",
     "to": "2021-12-03"
    }
   ],
   "name": "withdrawal_approval_duration_null",
   "passed": true
  },
  {
   "detail": {
    "relationships": 10,
    "returned": 7,
    "root": "task:pedroza-gregory-discretionary-comparison",
    "status": 200,
    "truncated": false
   },
   "name": "walk:task:pedroza-gregory-discretionary-comparison",
   "passed": true
  },
  {
   "detail": {
    "relationships": 7,
    "returned": 4,
    "root": "document:pedroza-gregory-comparison-contract-20261116",
    "status": 200,
    "truncated": false
   },
   "name": "walk:document:pedroza-gregory-comparison-contract-20261116",
   "passed": true
  },
  {
   "detail": {
    "relationships": 8,
    "returned": 5,
    "root": "document:pedroza-gregory-comparison-data-quality-20261116",
    "status": 200,
    "truncated": false
   },
   "name": "walk:document:pedroza-gregory-comparison-data-quality-20261116",
   "passed": true
  },
  {
   "detail": {
    "relationships": 7,
    "returned": 4,
    "root": "task:pedroza-gregory-lifecycle-comparison-data-gap",
    "status": 200,
    "truncated": false
   },
   "name": "walk:task:pedroza-gregory-lifecycle-comparison-data-gap",
   "passed": true
  },
  {
   "detail": {
    "edge_id": "edge:1c3dfb586498e0dab5c1c422f8c7ceb48e5c47a085f01e4eb15222384ff1e5d5",
    "found_from_each_endpoint": true,
    "from": "document:pedroza-gregory-comparison-contract-20261116",
    "to": "task:pedroza-gregory-discretionary-comparison"
   },
   "name": "same_edge_bidirectional:document:pedroza-gregory-comparison-contract-20261116",
   "passed": true
  },
  {
   "detail": {
    "edge_id": "edge:bee76783e0dc4dd967583e31524612e46ab408cd6b0a6119c18a5b1b65faf8c0",
    "found_from_each_endpoint": true,
    "from": "document:pedroza-gregory-comparison-data-quality-20261116",
    "to": "task:pedroza-gregory-discretionary-comparison"
   },
   "name": "same_edge_bidirectional:document:pedroza-gregory-comparison-data-quality-20261116",
   "passed": true
  },
  {
   "detail": {
    "edge_id": "edge:8b00d53f741417983f6fc0a074a750c6f6dca91ac58f23d7618624ca5c1b6eb8",
    "found_from_each_endpoint": true,
    "from": "task:pedroza-gregory-lifecycle-comparison-data-gap",
    "to": "task:pedroza-gregory-discretionary-comparison"
   },
   "name": "same_edge_bidirectional:task:pedroza-gregory-lifecycle-comparison-data-gap",
   "passed": true
  },
  {
   "detail": {
    "keys": [
     "graph",
     "query",
     "total",
     "returned",
     "items",
     "next",
     "revision",
     "live_revision",
     "coverage"
    ],
    "next": null,
    "returned": [
     {
      "comparison_status": "not_estimable",
      "id": "task:pedroza-gregory-discretionary-comparison"
     }
    ],
    "status": 200
   },
   "name": "public_exact_id_query",
   "passed": true
  }
 ],
 "at": "2026-11-16T11:33:25.837Z",
 "failed": 0,
 "ids": {
  "contract": "document:pedroza-gregory-comparison-contract-20261116",
  "gap": "task:pedroza-gregory-lifecycle-comparison-data-gap",
  "parent": "task:pedroza-gregory-discretionary-comparison",
  "quality": "document:pedroza-gregory-comparison-data-quality-20261116"
 },
 "passed": 20,
 "public_urls": {
  "contract": "https://miscsubjects.com/graph/object.json?id=document%3Apedroza-gregory-comparison-contract-20261116",
  "gap": "https://miscsubjects.com/graph/object.json?id=task%3Apedroza-gregory-lifecycle-comparison-data-gap",
  "parent": "https://miscsubjects.com/graph/object.json?id=task%3Apedroza-gregory-discretionary-comparison",
  "quality": "https://miscsubjects.com/graph/object.json?id=document%3Apedroza-gregory-comparison-data-quality-20261116"
 },
 "scope": "Actual deployed API persistence, stored result retrieval, exact-ID public query and shared-edge reciprocal traversal; not a statistical comparison engine or complete case population."
}
```

- **as_of_local_date**: 2026-11-16
- **comparison_status**: not_estimable
- **created_at**: 2026-11-16T11:30:58.894Z
- **current_result**: 

```json
{
 "coverage_gap_ref": "task:pedroza-gregory-lifecycle-comparison-data-gap",
 "estimate": null,
 "misconduct_finding": null,
 "reason": "No validated countywide lifecycle comparison population with required covariates and outcome observation.",
 "status": "not_estimable"
}
```

- **date_quality**: 

```json
{
 "county_concentrations": [
  {
   "count": 4403,
   "passed_date": "2023-12-31T00:00:00"
  },
  {
   "count": 1443,
   "passed_date": "2025-12-31T00:00:00"
  }
 ],
 "example": {
  "client": "napa",
  "file": "21-026",
  "interpretation": "Legislative field anomaly/semantics require source validation; not a permit approval duration.",
  "intro_date": "2021-02-01",
  "matter_id": 1178,
  "passed_date": "2023-12-31",
  "status": "Agenda Ready",
  "title": "Approval of 2021 Meeting Calendar"
 },
 "forbidden_proxy": "MatterPassedDate minus MatterIntroDate is not a validated application approval duration.",
 "future_rule": "Scheduled future rows must not count as completed decision outcomes.",
 "future_scheduled_after_cutoff": [
  {
   "agenda_items": 185,
   "client": "napa",
   "cutoff_local_date": "2026-11-16",
   "meetings": 6
  },
  {
   "agenda_items": 46,
   "client": "napacity",
   "cutoff_local_date": "2026-11-16",
   "meetings": 1
  }
 ],
 "negative_intervals": [
  {
   "client": "napa",
   "negative_count": 1159,
   "rows_with_both_dates": 6131
  },
  {
   "client": "napacity",
   "negative_count": 2,
   "rows_with_both_dates": 5423
  }
 ]
}
```

- **document_role**: data_quality_report
- **inventory**: 

```json
[
 {
  "action_name_nonempty": 626,
  "agenda_items": 33584,
  "client": "napa",
  "failed_event_item_pages": 0,
  "items_linked_to_matter_id": 7502,
  "items_with_mover": 83,
  "items_with_nonempty_attachment_list": 6252,
  "items_with_seconder": 83,
  "jurisdiction": "Napa County",
  "linked_matter_ids_missing_from_snapshot": 0,
  "matter_agenda_date_nonnull": 7596,
  "matter_cost_nonnull": 0,
  "matter_enactment_date_nonnull": 80,
  "matter_intro_date_nonnull": 7598,
  "matter_passed_date_nonnull": 6131,
  "matters": 7598,
  "meeting_date_max": "2026-12-23",
  "meeting_date_min": "2021-04-15",
  "meetings": 838,
  "minutes_note_nonempty": 4941,
  "missing_enactment_number": 4768,
  "missing_matter_requester": 4,
  "unique_event_item_ids": 33584,
  "unique_matter_ids": 7598,
  "unique_matter_ids_linked_by_items": 7361
 },
 {
  "action_name_nonempty": 5796,
  "agenda_items": 13615,
  "client": "napacity",
  "failed_event_item_pages": 0,
  "items_linked_to_matter_id": 6229,
  "items_with_mover": 2990,
  "items_with_nonempty_attachment_list": 5513,
  "items_with_seconder": 2988,
  "jurisdiction": "City of Napa",
  "linked_matter_ids_missing_from_snapshot": 0,
  "matter_agenda_date_nonnull": 6242,
  "matter_cost_nonnull": 0,
  "matter_enactment_date_nonnull": 0,
  "matter_intro_date_nonnull": 6239,
  "matter_passed_date_nonnull": 5425,
  "matters": 6242,
  "meeting_date_max": "2026-11-17",
  "meeting_date_min": "2010-06-15",
  "meetings": 641,
  "minutes_note_nonempty": 3095,
  "missing_enactment_number": 4763,
  "missing_matter_requester": 2607,
  "unique_event_item_ids": 13615,
  "unique_matter_ids": 6242,
  "unique_matter_ids_linked_by_items": 6178
 }
]
```

- **inventory_limits**: 

```json
[
 "Counts describe retained source rows and nonempty fields, not unique permits or completed discretionary decisions.",
 "A source inventory can include presentations, agenda headers, minutes approval, bundled matters and multiple appearances of one case.",
 "Successful retrieval of all enumerated event pages does not establish complete historical records or case-file coverage.",
 "County event range in this API snapshot does not cover earlier tenure history. Other historical systems require separate acquisition and reconciliation.",
 "MatterRequester is not a verified applicant identity; MatterCost is unavailable in both clients."
]
```

- **provenance**: 

```json
[
 {
  "bytes": 762744,
  "locator": "/var/lib/misc-sheets/napa-decision-inventory-napa-events.json",
  "sha256": "5608e2f65f6002a05850170b952e23bfcdd59df3c7219c4ca7de3fb26f86c628",
  "source_id": "https://webapi.legistar.com/v1/napa/Events"
 },
 {
  "bytes": 593085,
  "locator": "/var/lib/misc-sheets/napa-decision-inventory-napacity-events.json",
  "sha256": "4a00e2a330eac0489ef60d9b4fb8a5c01529b2b720992c298581441c17a86447",
  "source_id": "https://webapi.legistar.com/v1/napacity/Events"
 },
 {
  "bytes": 13273676,
  "locator": "/var/lib/misc-sheets/napa-decision-inventory-napa-matters.json",
  "sha256": "18b39bd24b7ca6f5adeda5569eae7eacb4ee6f81570a9faa475104e8f7c83c31",
  "source_id": "https://webapi.legistar.com/v1/napa/Matters"
 },
 {
  "bytes": 8893531,
  "locator": "/var/lib/misc-sheets/napa-decision-inventory-napacity-matters.json",
  "sha256": "dc28bfddafcdb4493bacda61ea069775db148f4343c9b4b0083232906f10c1ed",
  "source_id": "https://webapi.legistar.com/v1/napacity/Matters"
 },
 {
  "bytes": 58107485,
  "locator": "/var/lib/misc-sheets/napa-decision-items-napa.jsonl",
  "sha256": "bcf16de3875f4187de7350330571787ab6c229bbde8ab6bde113fd172051b059",
  "source_id": "https://webapi.legistar.com/v1/napa/Events"
 },
 {
  "bytes": 33957776,
  "locator": "/var/lib/misc-sheets/napa-decision-items-napacity.jsonl",
  "sha256": "25555d153040358bc7972e3f92c1f42c697e141f762ed39f3d332da13c7f0497",
  "source_id": "https://webapi.legistar.com/v1/napacity/Events"
 },
 {
  "bytes": 347492,
  "locator": "/var/lib/misc-sheets/napa-official-napa-2387-votes.json",
  "sha256": "7294a313b74df2f05b837814f676cacb5ad7cbcc88af82c1dcd19b12ea57e547",
  "source_id": "https://webapi.legistar.com/v1/napa/Persons/2387/Votes"
 },
 {
  "bytes": 350557,
  "locator": "/var/lib/misc-sheets/napa-official-napa-2495-votes.json",
  "sha256": "7e5a779209049c7b969769afdc13e6386f1c029d47784f6ac4d77559b15f8205",
  "source_id": "https://webapi.legistar.com/v1/napa/Persons/2495/Votes"
 }
]
```

- **relations**: 

```json
[
 {
  "evidence": "Observed source inventory supporting the owner-requested comparison",
  "relation": "about",
  "to": "task:pedroza-gregory-discretionary-comparison"
 },
 {
  "evidence": "Four acquired case source PDFs",
  "relation": "sourced_from",
  "to": "source_observation:napa-pbes:planning:P21-00286"
 },
 {
  "evidence": "Existing approved graph",
  "relation": "in_case",
  "to": "pedroza-graph"
 }
]
```

- **source_inventory_ids**: 

```json
[
 "document:napa-legistar-inventory-2026-11-16",
 "document:napacity-legistar-inventory-2026-11-16",
 "document:napa-agendanet-inventory-2026-11-16"
]
```

- **source_snapshots**: 

```json
[
 {
  "bytes": 762744,
  "note": "Source snapshot retained on authorized remote host. Event-item JSONL preserves each exact query URL, raw response, response hash and observed timestamp.",
  "remote_path": "/var/lib/misc-sheets/napa-decision-inventory-napa-events.json",
  "sha256": "5608e2f65f6002a05850170b952e23bfcdd59df3c7219c4ca7de3fb26f86c628",
  "url": "https://webapi.legistar.com/v1/napa/Events"
 },
 {
  "bytes": 593085,
  "note": "Source snapshot retained on authorized remote host. Event-item JSONL preserves each exact query URL, raw response, response hash and observed timestamp.",
  "remote_path": "/var/lib/misc-sheets/napa-decision-inventory-napacity-events.json",
  "sha256": "4a00e2a330eac0489ef60d9b4fb8a5c01529b2b720992c298581441c17a86447",
  "url": "https://webapi.legistar.com/v1/napacity/Events"
 },
 {
  "bytes": 13273676,
  "note": "Source snapshot retained on authorized remote host. Event-item JSONL preserves each exact query URL, raw response, response hash and observed timestamp.",
  "remote_path": "/var/lib/misc-sheets/napa-decision-inventory-napa-matters.json",
  "sha256": "18b39bd24b7ca6f5adeda5569eae7eacb4ee6f81570a9faa475104e8f7c83c31",
  "url": "https://webapi.legistar.com/v1/napa/Matters"
 },
 {
  "bytes": 8893531,
  "note": "Source snapshot retained on authorized remote host. Event-item JSONL preserves each exact query URL, raw response, response hash and observed timestamp.",
  "remote_path": "/var/lib/misc-sheets/napa-decision-inventory-napacity-matters.json",
  "sha256": "dc28bfddafcdb4493bacda61ea069775db148f4343c9b4b0083232906f10c1ed",
  "url": "https://webapi.legistar.com/v1/napacity/Matters"
 },
 {
  "bytes": 58107485,
  "note": "Source snapshot retained on authorized remote host. Event-item JSONL preserves each exact query URL, raw response, response hash and observed timestamp.",
  "remote_path": "/var/lib/misc-sheets/napa-decision-items-napa.jsonl",
  "sha256": "bcf16de3875f4187de7350330571787ab6c229bbde8ab6bde113fd172051b059",
  "url": "https://webapi.legistar.com/v1/napa/Events"
 },
 {
  "bytes": 33957776,
  "note": "Source snapshot retained on authorized remote host. Event-item JSONL preserves each exact query URL, raw response, response hash and observed timestamp.",
  "remote_path": "/var/lib/misc-sheets/napa-decision-items-napacity.jsonl",
  "sha256": "25555d153040358bc7972e3f92c1f42c697e141f762ed39f3d332da13c7f0497",
  "url": "https://webapi.legistar.com/v1/napacity/Events"
 },
 {
  "bytes": 347492,
  "note": "Source snapshot retained on authorized remote host. Event-item JSONL preserves each exact query URL, raw response, response hash and observed timestamp.",
  "remote_path": "/var/lib/misc-sheets/napa-official-napa-2387-votes.json",
  "sha256": "7294a313b74df2f05b837814f676cacb5ad7cbcc88af82c1dcd19b12ea57e547",
  "url": "https://webapi.legistar.com/v1/napa/Persons/2387/Votes"
 },
 {
  "bytes": 350557,
  "note": "Source snapshot retained on authorized remote host. Event-item JSONL preserves each exact query URL, raw response, response hash and observed timestamp.",
  "remote_path": "/var/lib/misc-sheets/napa-official-napa-2495-votes.json",
  "sha256": "7e5a779209049c7b969769afdc13e6386f1c029d47784f6ac4d77559b15f8205",
  "url": "https://webapi.legistar.com/v1/napa/Persons/2495/Votes"
 }
]
```

- **test_scope**: Arithmetic/eligibility checks and actual API persistence/traversal are recorded separately. Passing these checks does not prove a deployed statistical comparison engine or exhaustive data.
- **timezone**: America/Los_Angeles
- **verification**: 

```json
{
 "checks": [
  {
   "actual": {
    "status": "observed_interval",
    "value": 42
   },
   "expected": {
    "status": "observed_interval",
    "value": 42
   },
   "name": "withdrawal_request_42_calendar_days",
   "passed": true
  },
  {
   "actual": {
    "status": "observed_interval",
    "value": 43
   },
   "expected": {
    "status": "observed_interval",
    "value": 43
   },
   "name": "withdrawal_confirmation_43_calendar_days",
   "passed": true
  },
  {
   "actual": {
    "status": "not_an_approval",
    "value": null
   },
   "expected": {
    "status": "not_an_approval",
    "value": null
   },
   "name": "withdrawal_cannot_be_approval",
   "passed": true
  },
  {
   "actual": {
    "status": "missing_date",
    "value": null
   },
   "expected": {
    "status": "missing_date",
    "value": null
   },
   "name": "missing_date_is_null_not_zero",
   "passed": true
  },
  {
   "actual": {
    "status": "date_conflict",
    "value": null
   },
   "expected": {
    "status": "date_conflict",
    "value": null
   },
   "name": "negative_interval_is_conflict",
   "passed": true
  },
  {
   "actual": {
    "interval": {
     "status": "observed_interval",
     "value": 0
    },
    "multiple": {
     "status": "undefined_ratio",
     "value": null
    }
   },
   "expected": {
    "interval": {
     "status": "observed_interval",
     "value": 0
    },
    "multiple": {
     "status": "undefined_ratio",
     "value": null
    }
   },
   "name": "same_day_not_infinite_ratio",
   "passed": true
  }
 ],
 "passed": 6,
 "scope": "In-memory arithmetic and eligibility reference functions. These checks do not establish a deployed statistical calculation service.",
 "tested_at": "2026-11-16T11:30:56.933Z"
}
```

- **vinedos_case**: 

```json
{
 "approval_duration": null,
 "case_ref": "source_observation:napa-pbes:planning:P21-00286",
 "comparison_estimate": null,
 "comparison_status": "not_estimable",
 "coverage_gaps": [
  "Actual completeness determination not established.",
  "Defensible matched comparison cohort not assembled.",
  "Four documents do not establish complete case-file coverage.",
  "Official participation, intervention or preferential treatment not established by these intervals.",
  "Original 2011 P06-01508 approval and associated decision record remain necessary to validate the earlier approval described in the 2021 staff letter."
 ],
 "dates": [
  {
   "date": "2021-10-21",
   "meaning": "submission date reported by County letters"
  },
  {
   "date": "2021-11-18",
   "meaning": "additional-information letter"
  },
  {
   "date": "2021-12-02",
   "meaning": "applicant withdrawal email"
  },
  {
   "date": "2021-12-03",
   "meaning": "County withdrawal confirmation"
  }
 ],
 "descriptive_intervals": [
  {
   "calendar_days": 28,
   "from": "2021-10-21",
   "meaning": "reported submission to additional-information letter",
   "to": "2021-11-18"
  },
  {
   "calendar_days": 42,
   "from": "2021-10-21",
   "meaning": "reported submission to applicant withdrawal request",
   "to": "2021-12-02"
  },
  {
   "calendar_days": 43,
   "from": "2021-10-21",
   "meaning": "reported submission to County withdrawal confirmation",
   "to": "2021-12-03"
  }
 ],
 "document_refs": [
  "document:sha256:2e00bc2fe82691b8132a87a9d14e826e9c3a77ea64fadd0694b6b61a2af0d316",
  "document:sha256:753a2f3e31e8f989d7198195fea078f5711465501a817bd7f30ffe8c5affc527",
  "document:sha256:9e8e449984fe5c8d1ed59b777612a9efdf3009058ee411ba3c2e5d0f628f5b27",
  "document:sha256:57d550eaf6279126fcada64b735bcf6abbb314f4b5dc1ac9bc6f09b9e1eb3eb9"
 ],
 "interpretation": "This is one source-linked withdrawal lifecycle; it is not a 42-day or 43-day approval and cannot support countywide preferential-treatment estimates.",
 "other_date_observations": "Application signature 2021-10-15, transmittal 2021-10-22, ambiguous OCR receipt stamp suggesting 2021-10-29, portal upload/index dates 2021-12-15 and 2022-04-22 remain separate and cannot silently replace submission date.",
 "source_supported_disposition": "withdrawn"
}
```

- **visibility**: public
- **vote_quality**: 

```json
{
 "gregory": {
  "canonical_id": "person-ryan-gregory",
  "matched_items": 548,
  "matched_meeting_date_max": "2024-12-17",
  "matched_meeting_date_min": "2021-05-04",
  "person_id": 2387,
  "rows": 555,
  "unique_referenced_event_item_ids": 555,
  "unique_vote_ids": 555,
  "values": {
   "Absent": 1,
   "Excused": 11,
   "Recused": 2,
   "VotingNo": 1,
   "VotingYes": 540
  }
 },
 "pedroza": {
  "canonical_id": "ENT-PERSON-PEDROZA",
  "matched_items": 548,
  "matched_meeting_date_max": "2024-12-17",
  "matched_meeting_date_min": "2021-05-04",
  "person_id": 2495,
  "rows": 555,
  "unique_referenced_event_item_ids": 555,
  "unique_vote_ids": 555,
  "values": {
   "Absent": 17,
   "Excused": 26,
   "Recused": 8,
   "VotingYes": 504
  }
 },
 "rules": [
  "Preserve unmatched vote records and unresolved links.",
  "These source rows are not complete tenure vote totals.",
  "Recorded recusal is distinct from absence or being excused.",
  "Officeholding alone is not participation; a vote does not establish influence over every stage."
 ],
 "unmatched_event_item_ids_for_each": [
  79893,
  79903,
  99095,
  99096,
  99099,
  48534,
  115549
 ]
}
```


## Links out (this → other)

**about** (3)

- [Pedroza and Gregory discretionary-treatment comparison contract](../ac/document-pedroza-gregory-comparison-contract-20261116-acaa90d5.md) `document:pedroza-gregory-comparison-contract-20261116`
- [Pedroza and Gregory discretionary economic advantage comparison](../../task/task-pedroza-gregory-discretionary-comparison-bd095afa.md) `task:pedroza-gregory-discretionary-comparison`
- [Acquire and reconcile actual case lifecycle records and the countywide comparison population](../../task/task-pedroza-gregory-lifecycle-comparison-data-gap-390bddc9.md) `task:pedroza-gregory-lifecycle-comparison-data-gap`

**in_case** (1)

- [Pedroza / Pedroxa investigation — Murray and Pedroza, canonical evidence and source graph](../../graph/pedroza-graph-4dca0885.md) `pedroza-graph`

**sourced_from** (4)

- [Napa historical AgendaNet inventory —28 published collections](../f4/document-napa-agendanet-inventory-2026-11-16-f4e80f27.md) `document:napa-agendanet-inventory-2026-11-16`
- [Napa County decision-source inventory, November 16, 2026](../fc/document-napa-legistar-inventory-2026-11-16-fc3880ad.md) `document:napa-legistar-inventory-2026-11-16`
- [City of Napa decision-source inventory, November 16, 2026](../4a/document-napacity-legistar-inventory-2026-11-16-4ad6ec3a.md) `document:napacity-legistar-inventory-2026-11-16`
- [Vinedos AP LLC — P21-00286 erosion-control split application](../../_sheets/document-sha256-2e00bc2fe82691b8132a87a9d14e826e9c3a77ea64fa-f495d5d8.md#row-source_observation:napa-pbes:planning:P21-00286) `source_observation:napa-pbes:planning:P21-00286`


## Links in (other → this)

**about** (4)

- [Napa investigation — complete delivery register and remaining evidence requirements](../bc/document-napa-investigation-delivery-20261116-bc940b6c.md) `document:napa-investigation-delivery-20261116`
- [Complete Pedroza graph and site reconciliation](../ca/document-pedroza-reconciliation-2026-11-15-cadfc4c1.md) `document:pedroza-reconciliation-2026-11-15`
- [Pedroza requests, statuses, returns and object graph explanation](../52/document-pedroza-request-register-2026-11-15-52c04556.md) `document:pedroza-request-register-2026-11-15`
- [Pedroza and Gregory discretionary economic advantage comparison](../../task/task-pedroza-gregory-discretionary-comparison-bd095afa.md) `task:pedroza-gregory-discretionary-comparison`

**sourced_from** (2)

- [Pedroza and Gregory discretionary-treatment comparison contract](../ac/document-pedroza-gregory-comparison-contract-20261116-acaa90d5.md) `document:pedroza-gregory-comparison-contract-20261116`
- [Acquire and reconcile actual case lifecycle records and the countywide comparison population](../../task/task-pedroza-gregory-lifecycle-comparison-data-gap-390bddc9.md) `task:pedroza-gregory-lifecycle-comparison-data-gap`


## Edit history

- 2026-11-16T11:31:30.955Z edit: Link existing comparison contract, quality report and lifecycle coverage task through shared canonical relations.
- 2026-11-16T11:37:31.172Z edit: Attach actual deployed API verification: canonical persistence, not_estimable retrieval, shared-edge reciprocal traversal and public exact-ID query. Keep six arithmetic tests distinct from a statistical engine.
- 2026-11-16T12:34:15.689Z edit: Reconcile the obtained Napa records, request coverage, new sourced facts and execution contracts; preserve original evidence and unresolved gaps
