# Pedroza / Pedroxa investigation — Murray and Pedroza, canonical evidence and source graph

`pedroza-graph` · type `graph` · [JSON](pedroza-graph-4dca0885.json)

## Record

- **id**: pedroza-graph
- **type**: graph
- **name**: Pedroza / Pedroxa investigation — Murray and Pedroza, canonical evidence and source graph
- **completeness**: 

```json
{
 "current_request_register": "document:pedroza-request-register-2026-11-15",
 "source_snapshot_note": "Earlier offline-export descriptions are retained in source_snapshot_completeness. Current API/MCP/canvas execution and request reconciliation are documented by current verification objects.",
 "state": "deployed_queryable_graph_of_available_corpus",
 "unresolved": [
  {
   "affected_ref": "sheetrow:19qvPIDzPqq7lLMH2yuBuLHrUeVLhztJfDqcUgxP9PlY:0:73",
   "checked": {
    "cloud_prefixes": [
     [
      "napa",
      0,
      false
     ],
     [
      "pedroza",
      0,
      false
     ],
     [
      "private-exports/",
      1,
      false
     ],
     [
      "graph/",
      0,
      false
     ],
     [
      "workspaces/",
      0,
      false
     ]
    ],
    "historical_inventory_rows": [
     73,
     74,
     75,
     76,
     77,
     78,
     79,
     80,
     81,
     82,
     83
    ],
    "remote_workspace": {
     "matches": 0,
     "queries": [
      "napa-graph",
      "pedroza"
     ]
    }
   },
   "description": "The totality inventory reports separate workspace graph and staging volumes. Those source files do not appear in the authenticated build workspace searches for napa-graph or pedroza, checked Google Cloud Storage prefixes, connected Drive name searches, or the named checkout. Their inventory rows are available. The underlying workspace datasets and any unlisted sources elsewhere cannot be declared included.",
   "id": "workspace-graph-rows",
   "type": "missing_source_bytes"
  },
  {
   "description": "28 entries in the request packet are labeled scope summaries rather than submitted text. A receipt is not request wording. Separate first-hand sent-email text and agency evidence are surfaced where a matching message was available.",
   "id": "original-request-wording",
   "type": "not_recovered_from_available_sources"
  },
  {
   "description": "Current request register links 75 returned records: 69 files and 6 returned emails. This refresh retained and verified 42 additional returns. An agency release announcement and a verified retained file are separate states; inaccessible, unproduced, or unobserved records remain outside verified coverage.",
   "id": "unreleased-or-unlinked-documents",
   "type": "not_observed"
  },
  {
   "description": "Workbooks capture unformatted cell values, tab names, and row locations. Formatting, comments, link chips/notes, and formulas as distinct editable objects are not embedded. Formula output is captured as returned by Google Sheets.",
   "id": "sheet-metadata",
   "type": "not_in_snapshot"
  },
  {
   "description": "Earlier releases retain their original evidence and stated privacy exceptions. The latest refresh adds 42 verified original byte containers, with private access for raw correspondence and extracted text. Other source inventory entries with locators only remain explicitly identified.",
   "id": "source-binaries",
   "type": "separate_source_artifacts"
  },
  {
   "description": "Access URLs and private contact or street details were filtered. One unrelated Sonoma Sheriff tab was excluded. Historical allegations remain attributed to their sources, and proposed leads and claims are not promoted.",
   "id": "source-text-redactions",
   "type": "intentional_omission"
  },
  {
   "affected_ref": "source:sheet:1wbGCjmFlATq23Mp0-6_kTQt1bzqlgGGqwt2juOYRvl0:698649583",
   "description": "The workbook now enumerates 742 reported file paths and sizes, including 61 from its later search wave. Until the underlying workspace is available, these entries describe its inventory, not independently recovered files. Original agency and other sources recovered separately are linked under documents.",
   "id": "murray-fleet-original-bodies",
   "type": "missing_source_bytes"
  },
  {
   "description": "The original state Form 410s, the redacted county filing copies, the county waste audit, the Sonoma proposal, and four other public PDFs are embedded. The appointment HTML is linked. Additional unproduced Form 700s, invoices, emails, and fleet binaries are separately identified.",
   "id": "murray-current-source-materials",
   "type": "partial_originals"
  },
  {
   "description": "City and County production is pending. CalRecycle and DFPI received emailed requests, with their formal case numbers pending. The superior court civil search remains unfiled because electronic access requires CAPTCHA and staff search requires a payment card. Private books and conditional leads remain in the inventory.",
   "id": "murray-followup-pending-records",
   "type": "partial_originals"
  }
 ]
}
```

- **coverage**: 

```json
{
 "discovery": {
  "current_canonical_url": "https://miscsubjects.com/exports/pedroza-canonical.json",
  "external_cited_urls": 4867,
  "public_query_observed": {
   "results_for_pedroza_articles": 0,
   "results_for_pedroza_atlas_people": 0
  },
  "unavailable_build_routes": {
   "/exports/pedroza-protocol-current.json": 404,
   "/pedroza/protocol.json": 404,
   "/pedroza/records.json": 404
  }
 },
 "filings": {
  "agency_workbook_count": 1,
  "case_nodes": 106,
  "ledger_rows": 95,
  "linked_correspondence_count": 121,
  "ocr_pages": 92,
  "official_custodian_source_refs": 32,
  "older_release_containers_embedded": 28,
  "older_release_containers_not_embedded": 1,
  "older_release_originals_verified": 29,
  "original_wording_in_packet": 67,
  "pdf_count": 32,
  "pdf_pages": 220,
  "release_count": 33,
  "scope_summaries_in_packet": 28,
  "verified_file_bytes": 33,
  "verified_original_bytes_total": 26995439,
  "verified_releases_before_murray_update": 29,
  "verified_state_pdf_count": 4
 },
 "graph": {
  "all_embedded_original_source_containers": 54,
  "dossier_row_classes": {
   "campaign_finance_observation": 78,
   "case_topic_observation": 283,
   "claim_check": 2124,
   "coverage_gap": 52,
   "document_inventory_observation": 97,
   "dossier_context": 91,
   "entity_resolution_candidate": 1007,
   "media_extraction": 2123,
   "monetary_observation": 114,
   "office_or_biography_observation": 55,
   "ole_health_financial_or_decision_observation": 357,
   "other_dossier_observation": 953,
   "relationship_evidence_observation": 214,
   "relationship_path_candidate": 92,
   "research_batch_observation": 974,
   "research_note": 29,
   "source_discovery_observation": 257,
   "source_reported_resolution": 12,
   "vote_or_agenda_observation": 10823
  },
  "edge_count": 1369,
  "record_count": 1423,
  "records_by_input_snapshot": {
   "authenticated_build": {
    "edges": 80,
    "records": 166
   },
   "historical_person_attachment": {
    "edges": 107,
    "records": 106
   },
   "previous_handoff": {
    "edges": 80,
    "records": 166
   },
   "public_article": {
    "edges": 33,
    "records": 130
   }
  },
  "records_by_type": {
   "agency_acknowledgment_with_tracking_number": 1,
   "agency_closure_notice": 10,
   "agency_generic_auto_acknowledgment": 3,
   "agency_release_notice": 7,
   "agency_request_update": 5,
   "agency_submission_receipt": 76,
   "business": 6,
   "correspondence": 5,
   "document": 96,
   "fact": 92,
   "historical_author_note": 1,
   "native_task": 21,
   "organization": 28,
   "outbound_message": 44,
   "person": 4,
   "proposed_evidence_acquisition": 183,
   "protocol_task": 305,
   "public_office": 5,
   "public_records_request": 106,
   "sheet_reported_task": 288,
   "task_receipt": 1,
   "thread_reply_or_forward": 4,
   "web_page": 132
  },
  "unresolved_legacy_source_ids": 0
 },
 "murray": {
  "agency_cases_updated": 6,
  "embedded_original_containers": 26,
  "exact_source_urls": 16,
  "gmail_dispatches_verified_with_cc": 13,
  "official_followup_public_sources_inspected": 11,
  "populated_additive_sheet_rows": 1608,
  "portal_filings_verified": 8,
  "proposed_or_cross_referenced_request_rows": 96,
  "recovered_campaign_portal_pdfs": 12,
  "recovered_original_documents": 27,
  "recovered_state_form_410_pdfs": 4,
  "reported_fleet_bytes": 335054321,
  "reported_fleet_files": 742,
  "reported_fleet_pdfs": 230,
  "reported_fleet_sessions": 75,
  "source_redactions": {
   "contact": 491,
   "credential": 0,
   "street": 59,
   "threat": 0,
   "url": 2
  },
  "tracked_followups_verified_with_cc": 8,
  "verified_pdf_pages_transcribed": 194
 },
 "tasks": {
  "case_native_receipts": [
   "receipt:build:pedroza-at-06-t-0373"
  ],
  "native_case_tasks": 21,
  "native_states": {
   "open": 10,
   "taken": 11
  },
  "queue_rows_including_header": 289,
  "queue_source_states": {
   "COMPLETED": 287,
   "IN PROGRESS": 1
  },
  "queue_task_rows": 288,
  "snapshot_source_states": {
   "BLOCKED — OWNER DECISION": 19,
   "COMPLETED": 213,
   "DELEGATED": 37,
   "IN PROGRESS": 19,
   "Open": 15,
   "native task": 2
  },
  "snapshot_task_count": 305
 },
 "workbooks": {
  "captured_tabs": 48,
  "distinct_retained_row_values": 23185,
  "dossier_comparison": {
   "different": 0,
   "newerOnly": 336,
   "olderOnly": 0,
   "same": 19399
  },
  "full_value_captures": 9,
  "murray_tab_refresh": {
   "changed_link": {
    "current_digest": "32a47ee3ac02f0d02d31f771fa6e87f85a2635f51bbed227f55ca42c5687e480",
    "observation": "One changed link cell retained as a fresh value while preserving the earlier row digest.",
    "previous_digest": "6b072875781aef5a35353f5e1ebdd94742de4942808b5a051e5c5271e1881d5b",
    "row_ref": "sheetrow:1wbGCjmFlATq23Mp0-6_kTQt1bzqlgGGqwt2juOYRvl0:0:16503"
   },
   "description": "The two earlier tabs’ row coordinates matched the earlier export. Prior privacy-filtered representations are preserved, with the URL-only update noted here.",
   "previous_tabs": [
    {
     "added": [],
     "changed": 782,
     "changedIndices": [
      16503
     ],
     "gid": "0",
     "name": "Sheet1",
     "oldOnly": [],
     "populated": 19735,
     "tag": 781
    },
    {
     "added": [],
     "changed": 7,
     "changedIndices": [],
     "gid": "880214",
     "name": "TASK QUEUE",
     "oldOnly": [],
     "populated": 289,
     "tag": 7
    }
   ],
   "source_id": "source:workbook:1wbGCjmFlATq23Mp0-6_kTQt1bzqlgGGqwt2juOYRvl0"
  },
  "newer_dossier_rows": 19735,
  "older_dossier_rows": 19399,
  "populated_row_occurrences": 42770,
  "prior_archive_row_count": 39898,
  "source_books": 12,
  "source_redactions": {
   "cells": 58,
   "rows": 52
  }
 }
}
```

- **delivery_ref**: document:napa-investigation-delivery-20261116
- **investigation_scope**: Countywide decision-first Napa records audit, including Pedroza/Gregory documented involvement and defensible comparison requirements
- **investigation_status**: open_material_evidence_gaps
- **reconciliation**: 

```json
{
 "article_ids": [
  "article:hall-wines-ownership",
  "article:murray-assessment-appeals-board",
  "article:murray-fppc-2016-disclosures",
  "article:murray-local-people-advertising",
  "article:murray-pearls-refund",
  "article:murray-pedroza",
  "article:murray-rate-vote-contribution",
  "article:murray-treasurer-eight-years",
  "article:pedroza-airport-decisions",
  "article:pedroza-martini-winery-expense",
  "article:pedroza-ole-dental-agreement",
  "article:pedroza-public-office-timeline",
  "article:pedroza-recall-petition-deadline",
  "article:pedroza-regional-transport-and-housing",
  "article:pedroza-walt-ranch-votes"
 ],
 "complete_plain_text": "https://miscsubjects.com/graph/pedroza.txt",
 "facts_plain_text": "https://miscsubjects.com/graph/pedroza.txt?view=facts",
 "id": "document:pedroza-reconciliation-2026-11-15",
 "plain_text": "https://miscsubjects.com/graph/pedroza.txt?view=reconciliation"
}
```

- **request_register**: 

```json
{
 "agency_requests": 285,
 "approval_id": "event:pedroza-graph-owner-approval",
 "comparison_contract_ref": "document:pedroza-gregory-comparison-contract-20261116",
 "contract": "https://miscsubjects.com/graph/pedroza.json",
 "coverage_categories": 48,
 "coverage_ref": "document:napa-countywide-coverage-matrix-20261116",
 "data_quality_ref": "document:pedroza-gregory-comparison-data-quality-20261116",
 "decision_inventory_refs": [
  "document:napa-agendanet-inventory-2026-11-16",
  "document:napa-legistar-inventory-2026-11-16",
  "document:napacity-legistar-inventory-2026-11-16"
 ],
 "delivery_ref": "document:napa-investigation-delivery-20261116",
 "id": "document:pedroza-request-register-2026-11-15",
 "latest_verification_ref": "document:napa-graph-execution-verification-20261116",
 "linked_returns": 75,
 "new_verified_return_bytes": 34568534,
 "owner_request_ids": [
  "task:pedroza-owner-request:graph",
  "task:pedroza-owner-request:plain-and-reconciliation",
  "task:pedroza-owner-request:requests",
  "task:pedroza-owner-request:self-explanation",
  "task:napa-countywide-records-acquisition-2026-11-16",
  "task:pedroza-gregory-discretionary-comparison",
  "task:build-google-storage-cutover-20261116",
  "task:owner-request-napa-county-city-supplements-20261116",
  "task:owner-request-napa-personal-records-and-system-discovery-20261116"
 ],
 "owner_requests_plain_text": "https://miscsubjects.com/graph/pedroza.txt?view=owner_requests",
 "plain_text": "https://miscsubjects.com/graph/pedroza.txt?view=requests",
 "production_tracker_ref": "document:napa-countywide-production-tracker-20261116",
 "queries": {
  "case_history": {
   "depth": 2,
   "direction": "both",
   "id": "source_observation:napa-pbes:planning:P21-00286",
   "include_evidence": true,
   "limit": 200
  },
  "city_agenda_items": {
   "graph": "pedroza",
   "limit": 200,
   "q": "source_observation:legistar:napacity:event_item:",
   "type": "source_observation"
  },
  "comparison_rules": {
   "graph": "pedroza",
   "id": "document:pedroza-gregory-comparison-contract-20261116",
   "limit": 1
  },
  "complete_delivery": {
   "graph": "pedroza",
   "id": "document:napa-investigation-delivery-20261116",
   "limit": 1
  },
  "county_agenda_items": {
   "graph": "pedroza",
   "limit": 200,
   "q": "source_observation:legistar:napa:event_item:",
   "type": "source_observation"
  },
  "coverage": {
   "graph": "pedroza",
   "id": "document:napa-countywide-coverage-matrix-20261116",
   "limit": 1
  },
  "current_metrics": {
   "graph": "pedroza",
   "id": "source_observation:napa-pbes:planning:P21-00286",
   "limit": 1
  },
  "documented_gregory_recusals": {
   "graph": "pedroza",
   "limit": 200,
   "related": {
    "from": "person-ryan-gregory",
    "predicate": "recused_from"
   },
   "type": "source_observation"
  },
  "exact_object": {
   "graph": "pedroza",
   "id": "source_observation:napa-bos:2020-03-24:6G",
   "limit": 1
  },
  "historical_board_items": {
   "graph": "pedroza",
   "limit": 200,
   "q": "source_observation:agendanet:BOS:item:",
   "type": "source_observation"
  },
  "owner_instructions": {
   "graph": "pedroza",
   "limit": 200,
   "type": "task",
   "where": {
    "request_class": "owner_instruction"
   }
  },
  "requests": {
   "graph": "pedroza",
   "limit": 200,
   "type": "public_records_request"
  },
  "winery_owner_reciprocal": {
   "depth": 1,
   "direction": "both",
   "id": "company-hall-wines",
   "include_evidence": true,
   "limit": 200
  },
  "word_search": {
   "graph": "pedroza",
   "limit": 50,
   "q": "Napa Valley Petroleum"
  }
 },
 "query_usage": "Use graph:'pedroza' inside the JSON selector passed to GET /graph/query.json?q={URL-encoded JSON} or POST /api/jarticles/query. Query pages and walk pages accept limit1–200; use returned pagination rather than raising that limit. Walks use POST /api/graph/walk (or GET /graph/walk.json), depth0–20 per call, and direction in/out/both. Walk exploration is capped at10,000 discovered nodes; inspect truncation and expand a returned canonical node to continue. Query selector nesting is limited to20; query sort direction is asc/desc. Repeated canvas expansion does not mean an unbounded single request. Exact query example: https://miscsubjects.com/graph/query.json?q=%7B%22graph%22%3A%22pedroza%22%2C%22id%22%3A%22document%3Anapa-countywide-coverage-matrix-20261116%22%2C%22limit%22%3A1%7D",
 "reconciliation_ref": "document:pedroza-reconciliation-2026-11-15",
 "submitted_gap_supplements": 3,
 "text_extraction_limits": [
  {
   "document_id": "document:nextrequest:napa-county:74101534",
   "page": 13
  },
  {
   "document_id": "document:nextrequest:napa-county:74101534",
   "page": 14
  }
 ],
 "unsent_supplements": 5,
 "unsent_supplements_ref": "document:napa-countywide-unsent-gap-supplements-20261116",
 "updated_at": "2026-11-16T13:23:08.554646+00:00",
 "verification_ref": "document:pedroza-request-verification-2026-11-16",
 "verification_status": "REST/MCP, source, plaintext and browser execution verified in their recorded snapshots; complete paced-export latency passed at revision1276. Capacity limits, investigation gaps and whole-build Google cutover remain open."
}
```

- **source**: https://miscsubjects.com/exports/pedroza-canonical.json
- **source_sha256**: f71163d79630168c60b635fa9b057daa6322b5f1d3bc5a9e79d055d5c715fd17
- **source_snapshot_completeness**: 

```json
{
 "excluded_scope": [
  {
   "observed_rows": 12,
   "reason": "Separate Sonoma Sheriff request tab, with no Pedroza/Pedroxa match.",
   "tab": "CPRA — Sonoma Sheriff (production-obligated)",
   "workbook_id": "1zw9M3IbckFPL41aeDUxrHmvGXHCX_muLyht8NEG1d04"
  }
 ],
 "state": "completed_export_of_retrieved_corpus",
 "unresolved": [
  {
   "affected_ref": "sheetrow:19qvPIDzPqq7lLMH2yuBuLHrUeVLhztJfDqcUgxP9PlY:0:73",
   "checked": {
    "cloud_prefixes": [
     [
      "napa",
      0,
      false
     ],
     [
      "pedroza",
      0,
      false
     ],
     [
      "private-exports/",
      1,
      false
     ],
     [
      "graph/",
      0,
      false
     ],
     [
      "workspaces/",
      0,
      false
     ]
    ],
    "historical_inventory_rows": [
     73,
     74,
     75,
     76,
     77,
     78,
     79,
     80,
     81,
     82,
     83
    ],
    "remote_workspace": {
     "matches": 0,
     "queries": [
      "napa-graph",
      "pedroza"
     ]
    }
   },
   "description": "The totality inventory reports separate workspace graph and staging volumes. Those source files do not appear in the authenticated build workspace searches for napa-graph or pedroza, checked Google Cloud Storage prefixes, connected Drive name searches, or the named checkout. Their inventory rows are available. The underlying workspace datasets and any unlisted sources elsewhere cannot be declared included.",
   "id": "workspace-graph-rows",
   "type": "missing_source_bytes"
  },
  {
   "description": "28 entries in the request packet are labeled scope summaries rather than submitted text. A receipt is not request wording. Separate first-hand sent-email text and agency evidence are surfaced where a matching message was available.",
   "id": "original-request-wording",
   "type": "not_recovered_from_available_sources"
  },
  {
   "description": "The release corpus covers all 29 documents enumerated by five retrieved Napa County release notices. Other public links and documents in prior source logs are not all reopened here. This is not evidence that an unobserved response or document does not exist.",
   "id": "unreleased-or-unlinked-documents",
   "type": "not_observed"
  },
  {
   "description": "Workbooks capture unformatted cell values, tab names, and row locations. Formatting, comments, link chips/notes, and formulas as distinct editable objects are not embedded. Formula output is captured as returned by Google Sheets.",
   "id": "sheet-metadata",
   "type": "not_in_snapshot"
  },
  {
   "description": "The 29 earlier county releases were re-retrieved and verified against the prior fingerprints. Twenty-eight are embedded as original binary containers. The public-safety call record retains its document fingerprint, locator and privacy-filtered representation. Other independently identified records can have locators only as noted in their inventory.",
   "id": "source-binaries",
   "type": "separate_source_artifacts"
  },
  {
   "description": "The targeted public article and Atlas selectors found 0 Pedroza hits. The authenticated article and static JSON were verified independently; this export is an offline graph, not a claim that its records have been added to the build graph service.",
   "id": "indexed-graph",
   "type": "separate_system"
  },
  {
   "description": "Access URLs and private contact or street details were filtered. One unrelated Sonoma Sheriff tab was excluded. Historical allegations remain attributed to their sources, and proposed leads and claims are not promoted.",
   "id": "source-text-redactions",
   "type": "intentional_omission"
  },
  {
   "affected_ref": "source:sheet:1wbGCjmFlATq23Mp0-6_kTQt1bzqlgGGqwt2juOYRvl0:698649583",
   "description": "The workbook now enumerates 742 reported file paths and sizes, including 61 from its later search wave. Until the underlying workspace is available, these entries describe its inventory, not independently recovered files. Original agency and other sources recovered separately are linked under documents.",
   "id": "murray-fleet-original-bodies",
   "type": "missing_source_bytes"
  },
  {
   "description": "The original state Form 410s, the redacted county filing copies, the county waste audit, the Sonoma proposal, and four other public PDFs are embedded. The appointment HTML is linked. Additional unproduced Form 700s, invoices, emails, and fleet binaries are separately identified.",
   "id": "murray-current-source-materials",
   "type": "partial_originals"
  },
  {
   "description": "City and County production is pending. CalRecycle and DFPI received emailed requests, with their formal case numbers pending. The superior court civil search remains unfiled because electronic access requires CAPTCHA and staff search requires a payment card. Private books and conditional leads remain in the inventory.",
   "id": "murray-followup-pending-records",
   "type": "partial_originals"
  }
 ],
 "unresolved_source_ids_in_original_records": {}
}
```

- **subject_id**: ENT-PERSON-PEDROZA
- **visibility**: public

## Links out (this → other)

**about** (15)

- [Napa historical AgendaNet inventory —28 published collections](../document/f4/document-napa-agendanet-inventory-2026-11-16-f4e80f27.md) `document:napa-agendanet-inventory-2026-11-16`
- [Napa countywide records acquisition:48-category coverage matrix](../document/17/document-napa-countywide-coverage-matrix-20261116-17ad103b.md) `document:napa-countywide-coverage-matrix-20261116`
- [Napa precise residual acquisition supplements — submitted and unsent](../document/2d/document-napa-countywide-unsent-gap-supplements-20261116-2db70721.md) `document:napa-countywide-unsent-gap-supplements-20261116`
- [Napa investigation — complete delivery register and remaining evidence requirements](../document/bc/document-napa-investigation-delivery-20261116-bc940b6c.md) `document:napa-investigation-delivery-20261116`
- [Pedroza and Gregory discretionary-treatment comparison contract](../document/ac/document-pedroza-gregory-comparison-contract-20261116-acaa90d5.md) `document:pedroza-gregory-comparison-contract-20261116`
- [Complete Pedroza graph and site reconciliation](../document/ca/document-pedroza-reconciliation-2026-11-15-cadfc4c1.md) `document:pedroza-reconciliation-2026-11-15`
- [Pedroza requests, statuses, returns and object graph explanation](../document/52/document-pedroza-request-register-2026-11-15-52c04556.md) `document:pedroza-request-register-2026-11-15`
- [Finish the approved Google database and storage cutover](../task/task-build-google-storage-cutover-20261116-3f7c608b.md) `task:build-google-storage-cutover-20261116`
- [Napa County historical decision inventory and adversarial records audit](../task/task-napa-countywide-records-acquisition-2026-11-16-faee2f8f.md) `task:napa-countywide-records-acquisition-2026-11-16`
- [Owner instruction to submit the discussed Napa County and City audit supplements](../task/task-owner-request-napa-county-city-supplements-20261116-ef907e21.md) `task:owner-request-napa-county-city-supplements-20261116`
- [Pedroza and Gregory discretionary economic advantage comparison](../task/task-pedroza-gregory-discretionary-comparison-bd095afa.md) `task:pedroza-gregory-discretionary-comparison`
- [Build the canonical Pedroza object graph and execution contracts](../task/task-pedroza-owner-request-graph-592af864.md) `task:pedroza-owner-request:graph`
- [Deliver complete plain text and reconcile canonical facts with the site](../task/task-pedroza-owner-request-plain-and-reconciliation-81e361b8.md) `task:pedroza-owner-request:plain-and-reconciliation`
- [Make requests, statuses and returns independently queryable](../task/task-pedroza-owner-request-requests-9f7cfdc5.md) `task:pedroza-owner-request:requests`
- [Explain the graph through its own objects, requests and results](../task/task-pedroza-owner-request-self-explanation-a316d362.md) `task:pedroza-owner-request:self-explanation`

**has_case_task** (4)

- [Build the canonical Pedroza object graph and execution contracts](../task/task-pedroza-owner-request-graph-592af864.md) `task:pedroza-owner-request:graph`
- [Deliver complete plain text and reconcile canonical facts with the site](../task/task-pedroza-owner-request-plain-and-reconciliation-81e361b8.md) `task:pedroza-owner-request:plain-and-reconciliation`
- [Make requests, statuses and returns independently queryable](../task/task-pedroza-owner-request-requests-9f7cfdc5.md) `task:pedroza-owner-request:requests`
- [Explain the graph through its own objects, requests and results](../task/task-pedroza-owner-request-self-explanation-a316d362.md) `task:pedroza-owner-request:self-explanation`

**source_content** (1)

- [Pedroza original export manifest](../source_content/58/sha256-4db333577d6cf57dc5efc64e65e0ec21c2cdb29ffc9bc1f00e078-589a62ad.md) `sha256:4db333577d6cf57dc5efc64e65e0ec21c2cdb29ffc9bc1f00e0786f5d875cd69`


## Links in (other → this)

**about** (5)

- [Complete Pedroza graph and site reconciliation](../document/ca/document-pedroza-reconciliation-2026-11-15-cadfc4c1.md) `document:pedroza-reconciliation-2026-11-15`
- [Pedroza requests, statuses, returns and object graph explanation](../document/52/document-pedroza-request-register-2026-11-15-52c04556.md) `document:pedroza-request-register-2026-11-15`
- [Owner approval of the described Pedroza graph projection](../event/event-pedroza-graph-owner-approval-d9876972.md) `event:pedroza-graph-owner-approval`
- [Build the canonical Pedroza object graph and execution contracts](../task/task-pedroza-owner-request-graph-592af864.md) `task:pedroza-owner-request:graph`
- [Explain the graph through its own objects, requests and results](../task/task-pedroza-owner-request-self-explanation-a316d362.md) `task:pedroza-owner-request:self-explanation`

**in_case** (9198, first 200 listed)

- [Provecho Wine Company LLC](../business/ent-org-provecho-wine-company-llc-816bcef0.md) `ENT-ORG-PROVECHO-WINE-COMPANY-LLC`
- [Vinedos AP LLC](../business/ent-org-vinedos-ap-llc-2e90cb3e.md) `ENT-ORG-VINEDOS-AP-LLC`
- [Michael A. Murray](../person/3a/ent-person-michael-alan-murray-3ad58db1.md) `ENT-PERSON-MICHAEL-ALAN-MURRAY`
- [Alfredo Pedroza](../person/de/ent-person-pedroza-ded5664a.md) `ENT-PERSON-PEDROZA`
- [William H. Phelps (Bill Phelps)](../person/14/ent-person-william-h-phelps-148e5d44.md) `ENT-PERSON-WILLIAM-H-PHELPS`
- [Complete indexed BOS item and action register](../proposed_evidence_acquisition/acquisition-g001-f9e31fdc.md) `acquisition:G001`
- [City Council actions while Pedroza served](../proposed_evidence_acquisition/acquisition-g002-e0c5974d.md) `acquisition:G002`
- [Consent calendar underlying member votes](../proposed_evidence_acquisition/acquisition-g003-6f65619d.md) `acquisition:G003`
- [Amended, rescinded and superseded decisions](../proposed_evidence_acquisition/acquisition-g004-1ab24c1d.md) `acquisition:G004`
- [Closed-session public reporting](../proposed_evidence_acquisition/acquisition-g005-2e56c373.md) `acquisition:G005`
- [Appointments and delegations](../proposed_evidence_acquisition/acquisition-g006-5e46de8e.md) `acquisition:G006`
- [MTC/NVTA/BAHFA/UVWMA/NVWMA participation](../proposed_evidence_acquisition/acquisition-g007-52df4b7c.md) `acquisition:G007`
- [Machine-usable agenda metadata and attachment linkage](../proposed_evidence_acquisition/acquisition-g008-38a5990a.md) `acquisition:G008`
- [Meeting corrections and supplemental exhibits](../proposed_evidence_acquisition/acquisition-g009-09ef8472.md) `acquisition:G009`
- [Conflict and abstention records](../proposed_evidence_acquisition/acquisition-g010-2d36cb4e.md) `acquisition:G010`
- [All approved vendor awards and amendments](../proposed_evidence_acquisition/acquisition-g011-44501dc2.md) `acquisition:G011`
- [Evaluation and unsuccessful-bidder evidence](../proposed_evidence_acquisition/acquisition-g012-50e8cc76.md) `acquisition:G012`
- [Noncompetitive awards and exceptions](../proposed_evidence_acquisition/acquisition-g013-76fa1b5f.md) `acquisition:G013`
- [Subcontractors and assignees](../proposed_evidence_acquisition/acquisition-g014-76c6954c.md) `acquisition:G014`
- [Award-to-payment reconciliations](../proposed_evidence_acquisition/acquisition-g015-316787ba.md) `acquisition:G015`
- [Change orders and scope increases](../proposed_evidence_acquisition/acquisition-g016-ffddc2c3.md) `acquisition:G016`
- [Payment exceptions, retainage and credits](../proposed_evidence_acquisition/acquisition-g017-1c0f24d3.md) `acquisition:G017`
- [Loans, guarantees and credit support](../proposed_evidence_acquisition/acquisition-g018-2456d61b.md) `acquisition:G018`
- [Funding earmarks and transfers](../proposed_evidence_acquisition/acquisition-g019-21f5149c.md) `acquisition:G019`
- [Tax rebates, incentives, fee deferrals](../proposed_evidence_acquisition/acquisition-g020-3feaaab1.md) `acquisition:G020`
- [Debt forgiveness and enforcement settlements](../proposed_evidence_acquisition/acquisition-g021-4d926be0.md) `acquisition:G021`
- [Grant award and downstream recipients](../proposed_evidence_acquisition/acquisition-g022-5e667caa.md) `acquisition:G022`
- [Land-use approvals and named applicants](../proposed_evidence_acquisition/acquisition-g023-d0cf03ce.md) `acquisition:G023`
- [Exceptions to zoning / variance comparators](../proposed_evidence_acquisition/acquisition-g024-59dfc696.md) `acquisition:G024`
- [Subdivision and development-right changes](../proposed_evidence_acquisition/acquisition-g025-a3a44461.md) `acquisition:G025`
- [Mitigation conditions and releases](../proposed_evidence_acquisition/acquisition-g026-e5878050.md) `acquisition:G026`
- [Decision-date parcel ownership history](../proposed_evidence_acquisition/acquisition-g027-d5044a66.md) `acquisition:G027`
- [Recorded beneficial/financing interest instruments](../proposed_evidence_acquisition/acquisition-g028-11a4fece.md) `acquisition:G028`
- [Public easements / access rights](../proposed_evidence_acquisition/acquisition-g029-8f1a8b28.md) `acquisition:G029`
- [Project agents and applicant representatives](../proposed_evidence_acquisition/acquisition-g030-d8ef38c3.md) `acquisition:G030`
- [Preapplication and appeal communications](../proposed_evidence_acquisition/acquisition-g031-bf93e0c5.md) `acquisition:G031`
- [Permit noncompliance outcomes](../proposed_evidence_acquisition/acquisition-g032-a3f50c19.md) `acquisition:G032`
- [Assessment appeal reductions after entitlement](../proposed_evidence_acquisition/acquisition-g033-b36673a0.md) `acquisition:G033`
- [Vineyard-related discretionary permits](../proposed_evidence_acquisition/acquisition-g034-9cc34f3a.md) `acquisition:G034`
- [Legal entity historical officers/managers](../proposed_evidence_acquisition/acquisition-g035-7c455d83.md) `acquisition:G035`
- [Vendor beneficial/control disclosures held](../proposed_evidence_acquisition/acquisition-g036-b74cbb84.md) `acquisition:G036`
- [Vendor ID and legal-name resolution](../proposed_evidence_acquisition/acquisition-g037-2817225b.md) `acquisition:G037`
- [Related-party declarations for transaction](../proposed_evidence_acquisition/acquisition-g038-7917776d.md) `acquisition:G038`
- [Business-owned parcels tied to decisions](../proposed_evidence_acquisition/acquisition-g039-f3e4820e.md) `acquisition:G039`
- [Entity predecessor/successor continuity](../proposed_evidence_acquisition/acquisition-g040-bbab78ed.md) `acquisition:G040`
- [Assignment / substitution / novation approval](../proposed_evidence_acquisition/acquisition-g041-1bf41b3e.md) `acquisition:G041`
- [Payment recipient vs contract counterparty](../proposed_evidence_acquisition/acquisition-g042-8f209764.md) `acquisition:G042`
- [All public political contributions](../proposed_evidence_acquisition/acquisition-g043-9b093c4b.md) `acquisition:G043`
- [Public economic interests declarations](../proposed_evidence_acquisition/acquisition-g044-f09e0c0b.md) `acquisition:G044`
- [Peer officials conflict disclosures](../proposed_evidence_acquisition/acquisition-g045-9c844a2a.md) `acquisition:G045`
- [Behested payments and amendments](../proposed_evidence_acquisition/acquisition-g046-622f6f7f.md) `acquisition:G046`
- [Public gift/travel reimbursement records](../proposed_evidence_acquisition/acquisition-g047-389533f3.md) `acquisition:G047`
- [Official calendar meetings with decision parties](../proposed_evidence_acquisition/acquisition-g048-7ab1fb79.md) `acquisition:G048`
- [Public recusal advisory determinations](../proposed_evidence_acquisition/acquisition-g049-b8bf80dc.md) `acquisition:G049`
- [Political committee treasurer/vendor crosswalk](../proposed_evidence_acquisition/acquisition-g050-2baa1827.md) `acquisition:G050`
- [Independent expenditures supporting/opposing official](../proposed_evidence_acquisition/acquisition-g051-1bbca02a.md) `acquisition:G051`
- [Campaign debt and outstanding loans](../proposed_evidence_acquisition/acquisition-g052-8483cf36.md) `acquisition:G052`
- [Official registered lobbying disclosures](../proposed_evidence_acquisition/acquisition-g053-302f9b0a.md) `acquisition:G053`
- [Runner-up / exclusion criteria](../proposed_evidence_acquisition/acquisition-g054-0d4ab45b.md) `acquisition:G054`
- [Comparable permitted and denied applications](../proposed_evidence_acquisition/acquisition-g055-4208957d.md) `acquisition:G055`
- [Opportunity cost and alternatives](../proposed_evidence_acquisition/acquisition-g056-d9ab7bcb.md) `acquisition:G056`
- [Sole bidder / restrictive specs](../proposed_evidence_acquisition/acquisition-g057-e174132a.md) `acquisition:G057`
- [Market comparables and appraisals](../proposed_evidence_acquisition/acquisition-g058-5642d85e.md) `acquisition:G058`
- [Reversals / judicial mandates](../proposed_evidence_acquisition/acquisition-g059-3a563d0e.md) `acquisition:G059`
- [Multiagency transmittal packets](../proposed_evidence_acquisition/acquisition-g060-8c79a14d.md) `acquisition:G060`
- [City-County joint decisions](../proposed_evidence_acquisition/acquisition-g061-3f4c2998.md) `acquisition:G061`
- [Regional allocation beneficiaries](../proposed_evidence_acquisition/acquisition-g062-706fbce5.md) `acquisition:G062`
- [Transportation contractors and beneficiaries](../proposed_evidence_acquisition/acquisition-g063-67a48ab8.md) `acquisition:G063`
- [Authority contracts and ownership disclosures](../proposed_evidence_acquisition/acquisition-g064-dee4fc37.md) `acquisition:G064`
- [Specific authority contracts and waste-sector bids](../proposed_evidence_acquisition/acquisition-g065-8bb1359c.md) `acquisition:G065`
- [Recommendations carried into BOS action](../proposed_evidence_acquisition/acquisition-g066-12299604.md) `acquisition:G066`
- [Airport grant recipient obligations](../proposed_evidence_acquisition/acquisition-g067-b2af89d2.md) `acquisition:G067`
- [Parcel-specific acquisition and funding actions](../proposed_evidence_acquisition/acquisition-g068-bfec4ef9.md) `acquisition:G068`
- [FBO awarded and unsuccessful bidder chains](../proposed_evidence_acquisition/acquisition-g069-fbf3e64f.md) `acquisition:G069`
- [FBO tenant improvements and actual payments](../proposed_evidence_acquisition/acquisition-g070-f039887e.md) `acquisition:G070`
- [FBO amendments by delegated signatories](../proposed_evidence_acquisition/acquisition-g071-f3ecbfec.md) `acquisition:G071`
- [Airport lease forecast methodology](../proposed_evidence_acquisition/acquisition-g072-eaf6ff4d.md) `acquisition:G072`
- [Franchise revenue versus ratepayer collections](../proposed_evidence_acquisition/acquisition-g073-0fcbd9ab.md) `acquisition:G073`
- [Walt Ranch applicant/agent/owner chain](../proposed_evidence_acquisition/acquisition-g074-dd9f892e.md) `acquisition:G074`
- [OLE award approval vs payment and recusal](../proposed_evidence_acquisition/acquisition-g075-53386490.md) `acquisition:G075`
- [Vinedos AP parcel and financing chronology](../proposed_evidence_acquisition/acquisition-g076-ff1ac21f.md) `acquisition:G076`
- [Meyers Nave and investigation counsel spending](../proposed_evidence_acquisition/acquisition-g077-bc6e4f7e.md) `acquisition:G077`
- [Settlements and consequential disposition](../proposed_evidence_acquisition/acquisition-g078-7beb9b26.md) `acquisition:G078`
- [Existing record retention and custodianship maps](../proposed_evidence_acquisition/acquisition-g079-9fb530e4.md) `acquisition:G079`
- [Public document identifiers and version history](../proposed_evidence_acquisition/acquisition-g080-96488369.md) `acquisition:G080`
- [Government-held public-interest correspondence by decision](../proposed_evidence_acquisition/acquisition-g081-368e4b29.md) `acquisition:G081`
- [Production logs for past already-assembled records](../proposed_evidence_acquisition/acquisition-g082-b29445a5.md) `acquisition:G082`
- [Existing cross-reference tables](../proposed_evidence_acquisition/acquisition-g083-6d09e103.md) `acquisition:G083`
- [Prior exact public releases / duplicates](../proposed_evidence_acquisition/acquisition-g084-b2e19756.md) `acquisition:G084`
- [Decision-specific public conflicts counterevidence](../proposed_evidence_acquisition/acquisition-g085-78f84f3c.md) `acquisition:G085`
- [Audit remediation and compliance](../proposed_evidence_acquisition/acquisition-g086-9807cbfa.md) `acquisition:G086`
- [Publicly filed officeholder committees and controlled committees](../proposed_evidence_acquisition/acquisition-g087-6724fa94.md) `acquisition:G087`
- [MR-001 — Local People](../proposed_evidence_acquisition/acquisition-murray-mr-001-11d0a6a5.md) `acquisition:murray:MR-001`
- [MR-002 — Local People](../proposed_evidence_acquisition/acquisition-murray-mr-002-1f26eab5.md) `acquisition:murray:MR-002`
- [MR-003 — Local People](../proposed_evidence_acquisition/acquisition-murray-mr-003-6612efb2.md) `acquisition:murray:MR-003`
- [MR-004 — Local People](../proposed_evidence_acquisition/acquisition-murray-mr-004-8e1b1577.md) `acquisition:murray:MR-004`
- [MR-005 — Local People](../proposed_evidence_acquisition/acquisition-murray-mr-005-ce35ac42.md) `acquisition:murray:MR-005`
- [MR-006 — Local People](../proposed_evidence_acquisition/acquisition-murray-mr-006-d62c4eda.md) `acquisition:murray:MR-006`
- [MR-007 — Local People](../proposed_evidence_acquisition/acquisition-murray-mr-007-1aa9235e.md) `acquisition:murray:MR-007`
- [MR-008 — Local People](../proposed_evidence_acquisition/acquisition-murray-mr-008-d3efc0e5.md) `acquisition:murray:MR-008`
- [MR-009 — Local People](../proposed_evidence_acquisition/acquisition-murray-mr-009-4efd3cca.md) `acquisition:murray:MR-009`
- [MR-010 — Local People](../proposed_evidence_acquisition/acquisition-murray-mr-010-a370165b.md) `acquisition:murray:MR-010`
- [MR-011 — Local People](../proposed_evidence_acquisition/acquisition-murray-mr-011-344489cf.md) `acquisition:murray:MR-011`
- [MR-012 — Local People](../proposed_evidence_acquisition/acquisition-murray-mr-012-4f9cf947.md) `acquisition:murray:MR-012`
- [MR-013 — Campaign](../proposed_evidence_acquisition/acquisition-murray-mr-013-bc4ac67f.md) `acquisition:murray:MR-013`
- [MR-014 — Campaign](../proposed_evidence_acquisition/acquisition-murray-mr-014-869a1833.md) `acquisition:murray:MR-014`
- [MR-015 — Campaign](../proposed_evidence_acquisition/acquisition-murray-mr-015-b76f1de6.md) `acquisition:murray:MR-015`
- [MR-016 — Campaign](../proposed_evidence_acquisition/acquisition-murray-mr-016-b47e2d40.md) `acquisition:murray:MR-016`
- [MR-017 — Campaign](../proposed_evidence_acquisition/acquisition-murray-mr-017-1ee3dadb.md) `acquisition:murray:MR-017`
- [MR-018 — Campaign](../proposed_evidence_acquisition/acquisition-murray-mr-018-daf8b480.md) `acquisition:murray:MR-018`
- [MR-019 — Campaign](../proposed_evidence_acquisition/acquisition-murray-mr-019-5d184749.md) `acquisition:murray:MR-019`
- [MR-020 — County franchise](../proposed_evidence_acquisition/acquisition-murray-mr-020-4a9c9df2.md) `acquisition:murray:MR-020`
- [MR-021 — County franchise](../proposed_evidence_acquisition/acquisition-murray-mr-021-ed1d2d3e.md) `acquisition:murray:MR-021`
- [MR-022 — County franchise](../proposed_evidence_acquisition/acquisition-murray-mr-022-a5137b3b.md) `acquisition:murray:MR-022`
- [MR-023 — County franchise](../proposed_evidence_acquisition/acquisition-murray-mr-023-bad18da4.md) `acquisition:murray:MR-023`
- [MR-024 — County franchise](../proposed_evidence_acquisition/acquisition-murray-mr-024-1ec4e294.md) `acquisition:murray:MR-024`
- [MR-025 — County franchise](../proposed_evidence_acquisition/acquisition-murray-mr-025-e458bff7.md) `acquisition:murray:MR-025`
- [MR-026 — County franchise](../proposed_evidence_acquisition/acquisition-murray-mr-026-98177e0a.md) `acquisition:murray:MR-026`
- [MR-027 — County franchise](../proposed_evidence_acquisition/acquisition-murray-mr-027-6f556dc8.md) `acquisition:murray:MR-027`
- [MR-028 — County franchise](../proposed_evidence_acquisition/acquisition-murray-mr-028-d3ea3c3b.md) `acquisition:murray:MR-028`
- [MR-029 — County franchise](../proposed_evidence_acquisition/acquisition-murray-mr-029-5d619151.md) `acquisition:murray:MR-029`
- [MR-030 — City franchise](../proposed_evidence_acquisition/acquisition-murray-mr-030-6710e86f.md) `acquisition:murray:MR-030`
- [MR-031 — City franchise](../proposed_evidence_acquisition/acquisition-murray-mr-031-e6f39803.md) `acquisition:murray:MR-031`
- [MR-032 — City franchise](../proposed_evidence_acquisition/acquisition-murray-mr-032-df40da9f.md) `acquisition:murray:MR-032`
- [MR-033 — City franchise](../proposed_evidence_acquisition/acquisition-murray-mr-033-a286a76c.md) `acquisition:murray:MR-033`
- [MR-034 — City franchise](../proposed_evidence_acquisition/acquisition-murray-mr-034-8a5debc1.md) `acquisition:murray:MR-034`
- [MR-035 — City franchise](../proposed_evidence_acquisition/acquisition-murray-mr-035-73351579.md) `acquisition:murray:MR-035`
- [MR-036 — City franchise](../proposed_evidence_acquisition/acquisition-murray-mr-036-da09e7bd.md) `acquisition:murray:MR-036`
- [MR-037 — Public roles](../proposed_evidence_acquisition/acquisition-murray-mr-037-9e935d70.md) `acquisition:murray:MR-037`
- [MR-038 — Public roles](../proposed_evidence_acquisition/acquisition-murray-mr-038-8a452422.md) `acquisition:murray:MR-038`
- [MR-039 — Public roles](../proposed_evidence_acquisition/acquisition-murray-mr-039-0de1a5b7.md) `acquisition:murray:MR-039`
- [MR-040 — Public roles](../proposed_evidence_acquisition/acquisition-murray-mr-040-37589696.md) `acquisition:murray:MR-040`
- [MR-041 — Public roles](../proposed_evidence_acquisition/acquisition-murray-mr-041-8ccce9e0.md) `acquisition:murray:MR-041`
- [MR-042 — Public roles](../proposed_evidence_acquisition/acquisition-murray-mr-042-2cc551ab.md) `acquisition:murray:MR-042`
- [MR-043 — Public roles](../proposed_evidence_acquisition/acquisition-murray-mr-043-f0512bdb.md) `acquisition:murray:MR-043`
- [MR-044 — Entities](../proposed_evidence_acquisition/acquisition-murray-mr-044-7ad032c7.md) `acquisition:murray:MR-044`
- [MR-045 — Entities](../proposed_evidence_acquisition/acquisition-murray-mr-045-cf87d04a.md) `acquisition:murray:MR-045`
- [MR-046 — Entities](../proposed_evidence_acquisition/acquisition-murray-mr-046-d9dec1c1.md) `acquisition:murray:MR-046`
- [MR-047 — Entities](../proposed_evidence_acquisition/acquisition-murray-mr-047-96c89cc3.md) `acquisition:murray:MR-047`
- [MR-048 — Entities](../proposed_evidence_acquisition/acquisition-murray-mr-048-e4d0824a.md) `acquisition:murray:MR-048`
- [MR-049 — Entities](../proposed_evidence_acquisition/acquisition-murray-mr-049-3b237d2d.md) `acquisition:murray:MR-049`
- [MR-050 — Entities](../proposed_evidence_acquisition/acquisition-murray-mr-050-5732550e.md) `acquisition:murray:MR-050`
- [MR-051 — Other agencies](../proposed_evidence_acquisition/acquisition-murray-mr-051-467c0a58.md) `acquisition:murray:MR-051`
- [MR-052 — Other agencies](../proposed_evidence_acquisition/acquisition-murray-mr-052-65f66e68.md) `acquisition:murray:MR-052`
- [MR-053 — Other agencies](../proposed_evidence_acquisition/acquisition-murray-mr-053-cfb8e206.md) `acquisition:murray:MR-053`
- [MR-054 — Other agencies](../proposed_evidence_acquisition/acquisition-murray-mr-054-88cead59.md) `acquisition:murray:MR-054`
- [MR-055 — Other agencies](../proposed_evidence_acquisition/acquisition-murray-mr-055-678a4e82.md) `acquisition:murray:MR-055`
- [MR-056 — Other agencies](../proposed_evidence_acquisition/acquisition-murray-mr-056-c6ed2025.md) `acquisition:murray:MR-056`
- [MR-057 — Other agencies](../proposed_evidence_acquisition/acquisition-murray-mr-057-409d79e9.md) `acquisition:murray:MR-057`
- [MR-058 — Other agencies](../proposed_evidence_acquisition/acquisition-murray-mr-058-c480c487.md) `acquisition:murray:MR-058`
- [MR-059 — Process](../proposed_evidence_acquisition/acquisition-murray-mr-059-cba8c817.md) `acquisition:murray:MR-059`
- [MR-060 — Process](../proposed_evidence_acquisition/acquisition-murray-mr-060-fb46df09.md) `acquisition:murray:MR-060`
- [MR-061 — Process](../proposed_evidence_acquisition/acquisition-murray-mr-061-20dc7a91.md) `acquisition:murray:MR-061`
- [MR-062 — Process](../proposed_evidence_acquisition/acquisition-murray-mr-062-dadd9881.md) `acquisition:murray:MR-062`
- [MR-063 — County audit](../proposed_evidence_acquisition/acquisition-murray-mr-063-e1924c92.md) `acquisition:murray:MR-063`
- [MR-064 — Campaign rules](../proposed_evidence_acquisition/acquisition-murray-mr-064-9c31e03f.md) `acquisition:murray:MR-064`
- [MR-065 — Murray disclosures](../proposed_evidence_acquisition/acquisition-murray-mr-065-92c986e4.md) `acquisition:murray:MR-065`
- [MR-066 — Murray disclosures](../proposed_evidence_acquisition/acquisition-murray-mr-066-f36d1c4c.md) `acquisition:murray:MR-066`
- [MR-067 — Conflict codes](../proposed_evidence_acquisition/acquisition-murray-mr-067-b8058698.md) `acquisition:murray:MR-067`
- [MR-068 — Public appointment](../proposed_evidence_acquisition/acquisition-murray-mr-068-a4714cf5.md) `acquisition:murray:MR-068`
- [MR-069 — Ownership disclosures](../proposed_evidence_acquisition/acquisition-murray-mr-069-8cad25e8.md) `acquisition:murray:MR-069`
- [MR-070 — Bond financing](../proposed_evidence_acquisition/acquisition-murray-mr-070-2d642f9d.md) `acquisition:murray:MR-070`
- [MR-071 — Bond financing](../proposed_evidence_acquisition/acquisition-murray-mr-071-7f115cab.md) `acquisition:murray:MR-071`
- [MR-072 — UVWMA ownership](../proposed_evidence_acquisition/acquisition-murray-mr-072-2fdf5104.md) `acquisition:murray:MR-072`
- [MR-073 — NVWMA operations](../proposed_evidence_acquisition/acquisition-murray-mr-073-b431f602.md) `acquisition:murray:MR-073`
- [MR-074 — Northern RWS](../proposed_evidence_acquisition/acquisition-murray-mr-074-7b9a7091.md) `acquisition:murray:MR-074`
- [MR-075 — Northern financing](../proposed_evidence_acquisition/acquisition-murray-mr-075-154679ca.md) `acquisition:murray:MR-075`
- [MR-076 — Business permits](../proposed_evidence_acquisition/acquisition-murray-mr-076-c395d460.md) `acquisition:murray:MR-076`
- [MR-077 — Planning / public roll](../proposed_evidence_acquisition/acquisition-murray-mr-077-b3036e6b.md) `acquisition:murray:MR-077`
- [MR-078 — Napa On Ice](../proposed_evidence_acquisition/acquisition-murray-mr-078-eae58734.md) `acquisition:murray:MR-078`
- [MR-079 — Business names](../proposed_evidence_acquisition/acquisition-murray-mr-079-2517c726.md) `acquisition:murray:MR-079`
- [MR-080 — Contractor licensing](../proposed_evidence_acquisition/acquisition-murray-mr-080-6b76ae73.md) `acquisition:murray:MR-080`
- [MR-081 — Employer filings](../proposed_evidence_acquisition/acquisition-murray-mr-081-c1713696.md) `acquisition:murray:MR-081`
- [MR-082 — Adviser history](../proposed_evidence_acquisition/acquisition-murray-mr-082-c77c5659.md) `acquisition:murray:MR-082`
- [MR-083 — Disclosed CPA client](../proposed_evidence_acquisition/acquisition-murray-mr-083-5b0cb23b.md) `acquisition:murray:MR-083`
- [MR-084 — Civic organizations](../proposed_evidence_acquisition/acquisition-murray-mr-084-00bab8c4.md) `acquisition:murray:MR-084`
- [MR-085 — Civic public contracts](../proposed_evidence_acquisition/acquisition-murray-mr-085-9a547038.md) `acquisition:murray:MR-085`
- [MR-086 — Court records](../proposed_evidence_acquisition/acquisition-murray-mr-086-7c4862a4.md) `acquisition:murray:MR-086`
- [MR-087 — Service boundaries](../proposed_evidence_acquisition/acquisition-murray-mr-087-9c3791fc.md) `acquisition:murray:MR-087`
- [MR-088 — City 2025 rates](../proposed_evidence_acquisition/acquisition-murray-mr-088-aae4c978.md) `acquisition:murray:MR-088`
- [MR-089 — Private campaign books](../proposed_evidence_acquisition/acquisition-murray-mr-089-cc579348.md) `acquisition:murray:MR-089`
- [MR-090 — Private ownership](../proposed_evidence_acquisition/acquisition-murray-mr-090-d3e4f03b.md) `acquisition:murray:MR-090`
- [MR-091 — Campaign bookkeeper](../proposed_evidence_acquisition/acquisition-murray-mr-091-5b07a88e.md) `acquisition:murray:MR-091`
- [MR-092 — Civic source records](../proposed_evidence_acquisition/acquisition-murray-mr-092-31cb3b46.md) `acquisition:murray:MR-092`
- [MR-093 — Public-business campaign correspondence](../proposed_evidence_acquisition/acquisition-murray-mr-093-0bfa4b17.md) `acquisition:murray:MR-093`
- [MR-094 — State campaign filings](../proposed_evidence_acquisition/acquisition-murray-mr-094-232ecd55.md) `acquisition:murray:MR-094`
- [MR-095 — Recall administration](../proposed_evidence_acquisition/acquisition-murray-mr-095-00c080d1.md) `acquisition:murray:MR-095`
- [MR-096 — UVWMA franchise oversight](../proposed_evidence_acquisition/acquisition-murray-mr-096-33c2cc7e.md) `acquisition:murray:MR-096`
- [Airport Advisory Commission](../organization/18/agency-airport-advisory-commission-18b7ea15.md) `agency-airport-advisory-commission`
- [American Canyon Police Department](../organization/88/agency-american-canyon-police-department-88ad0ab4.md) `agency-american-canyon-police-department`
- [Association of Bay Area Governments (ABAG)](../organization/02/agency-association-of-bay-area-governments-abag-02c94102.md) `agency-association-of-bay-area-governments-abag`
- [Atlantic Aviation (Napa Jet Center, Inc.) FBO ground lease, license and operating agreement No. 230232B (30 yrs + 2x5 options)](../organization/97/agency-atlantic-aviation-napa-jet-center-inc-fbo-ground-leas-977b4224.md) `agency-atlantic-aviation-napa-jet-center-inc-fbo-ground-lease-license-and-operating-agreement-no-230232b-30-yrs-2x5-options`
- [BART Board of Directors](../organization/7e/agency-bart-board-of-directors-7ecb11cb.md) `agency-bart-board-of-directors`
- [Bay Area Air Quality Management District](../organization/cf/agency-bay-area-air-quality-management-district-cff82dd6.md) `agency-bay-area-air-quality-management-district`
- [Berryessa Garbage Service Zone 2 franchise extension (BOS, Dec 18 2018)](../organization/13/agency-berryessa-garbage-service-zone-2-franchise-extension-13232174.md) `agency-berryessa-garbage-service-zone-2-franchise-extension-bos-dec-18-2018`
- [Board of Supervisors refuses Grand Jury Recommendation 2 (transparency review of the FBO RFP process)](../organization/0e/agency-board-of-supervisors-refuses-grand-jury-recommendatio-0ef49fc9.md) `agency-board-of-supervisors-refuses-grand-jury-recommendation-2-transparency-review-of-the-fbo-rfp-process`
- [CAL FIRE](../organization/62/agency-cal-fire-623d6aca.md) `agency-cal-fire`
- [Cal OSHA](../organization/2e/agency-cal-osha-2ea9fe3b.md) `agency-cal-osha`
- [CalEPA](../organization/f4/agency-calepa-f41dc817.md) `agency-calepa`
- [California Board of Forestry](../organization/68/agency-california-board-of-forestry-68d87365.md) `agency-california-board-of-forestry`


## Edit history

- 2026-11-16T06:33:01.411Z edit: Expose the complete reconciliation and article references through the existing graph root.
- 2026-11-16T08:06:13.999Z edit: Complete the self-explaining owner request and agency request register.
- 2026-11-16T08:50:19.918Z edit: Reconcile current evidence dates and missing request-return edges.
- 2026-11-16T09:00:16.914Z edit: Record verified request coverage, self-description and execution results.
- 2026-11-16T12:34:53.381Z edit: Reconcile the obtained Napa records, request coverage, new sourced facts and execution contracts; preserve original evidence and unresolved gaps
- 2026-11-16T14:10:15.237Z edit: Reconcile nine agency-receipt-verified submissions into the existing285-request coverage and production tracker; preserve original wording, private source evidence, pending scope and production gaps.
- 2026-11-16T17:11:23.307Z edit: Attach measured execution proofs and update only their current status; preserve source gaps, original instructions and pending performance acceptance
- 2026-11-16T19:30:17.397Z edit: Attach the measured completed-export and incident-recovery receipts; close only scoped execution verification and preserve investigation, comparison, source and Google migration gaps.
