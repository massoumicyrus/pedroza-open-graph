# Public records request — Business entity and UCC public filing histories [Murray-Bizfile]

`request:california-secretary-of-state-business-programs:Murray-Bizfile` · type `public_records_request` · [JSON](request-california-secretary-of-state-business-programs-murr-980db3ca.json)

## Record

- **id**: request:california-secretary-of-state-business-programs:Murray-Bizfile
- **type**: public_records_request
- **title**: Public records request — Business entity and UCC public filing histories [Murray-Bizfile]
- **agency_case_numbers**: 

```json
[
 "26-1227"
]
```

- **agency_label**: California Secretary of State Business Programs
- **classification**: tracked_request_or_submission
- **created_at**: 2026-11-16T07:52:40.303Z
- **events**: 

```json
[
 {
  "at": "2026-11-13T22:51:38.000Z",
  "correspondence_id": "correspondence:gmail:1a1d71bfcd69518a",
  "source_id": "source:gmail:message:1a1d71bfcd69518a",
  "type": "outbound_message"
 },
 {
  "at": "2026-11-23T19:21:12Z",
  "correspondence_id": "correspondence:gmail:1a209db057f9500e",
  "source_id": "source:gmail:message:1a209db057f9500e",
  "type": "agency_closure_notice"
 }
]
```

- **latest_observed_state**: Closed by agency
- **latest_state_note**: 

```
The Secretary of State answered request Murray-Bizfile (its number 26-1227; business-entity filings for NRWS, NCRWS, NVIG, Napa On Ice, NRMC, Northern RWS, Northern Recycling, B & K Napa Waste and related entities, plus UCC filings) by pointing to free self-service copies on bizfile online, the paper order form for records not online, and UCC search. It said superseded Statements of Information are purged except the two most recent and that it holds no financial records for business entities. No documents were produced.
```

- **latest_status_at**: 2026-11-23T19:21:12Z
- **latest_status_evidence_id**: correspondence:gmail:1a209db057f9500e
- **latest_status_evidence_ids**: 

```json
[]
```

- **original_text**: 

```json
[
 {
  "correspondence_id": "correspondence:gmail:1a1d71bfcd69518a",
  "source_id": "correspondence:gmail:1a1d71bfcd69518a",
  "verification": "Sent or received CC provider message observed; public_text is a privacy-filtered transcription"
 }
]
```

- **provenance**: 

```json
[
 {
  "locator": "Observed sent message or agency receipt; source correspondence linked separately",
  "source_id": "correspondence:gmail:1a1d71bfcd69518a"
 }
]
```

- **relations**: 

```json
[
 {
  "evidence": "correspondence:gmail:1a1d71bfcd69518a",
  "evidence_status": "source_reported",
  "relation": "in_case",
  "to": "pedroza-graph"
 }
]
```

- **released_document_ids**: 

```json
[]
```

- **request_label_kind**: requester_reference_not_agency_number
- **return_state**: no_return_linked_in_reconciled_corpus
- **scope_status**: original_sent_text_available
- **status_reconciled_at**: 2026-11-16T07:53:37.762Z
- **submission_evidence_ids**: 

```json
[
 "correspondence:gmail:1a1d71bfcd69518a"
]
```

- **submission_state**: sent_message_verified
- **tracking_id**: Murray-Bizfile
- **visibility**: public

## Links out (this → other)

**in_case** (1)

- [Pedroza / Pedroxa investigation — Murray and Pedroza, canonical evidence and source graph](../graph/pedroza-graph-4dca0885.md) `pedroza-graph`


## Links in (other → this)

**correspondence_for_request** (2)

- [Public records request — Business entity and UCC public filing histories (Murray-Bizfile)](../outbound_message/correspondence-gmail-1a1d71bfcd69518a-7083a888.md) `correspondence:gmail:1a1d71bfcd69518a`
- [correspondence:gmail:1a209db057f9500e](../agency_closure_notice/correspondence-gmail-1a209db057f9500e-aa7b0b5f.md) `correspondence:gmail:1a209db057f9500e`

**related_to** (1)

- [Napa countywide records acquisition:48-category coverage matrix](../document/17/document-napa-countywide-coverage-matrix-20261116-17ad103b.md) `document:napa-countywide-coverage-matrix-20261116`


## Edit history

- 2026-11-16T07:53:37.930Z edit: Reconcile canonical request, dated agency evidence and return references.
- 2026-11-16T08:05:48.984Z edit: Complete the self-explaining owner request and agency request register.
- 2026-12-03T03:53:02.582Z edit: Add agency correspondence received after live revision 3860 (mail update 2026-12-02).
