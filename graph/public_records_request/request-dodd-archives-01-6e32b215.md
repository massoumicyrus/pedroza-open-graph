# California State Archives — DODD-ARCHIVES-01

`request:dodd-archives-01` · type `public_records_request` · [JSON](request-dodd-archives-01-6e32b215.json)

## Record

- **id**: request:dodd-archives-01
- **type**: public_records_request
- **title**: California State Archives — DODD-ARCHIVES-01
- **agency_label**: California State Archives
- **campaign**: dodd-records-2026-11-15
- **created_at**: 2026-11-16T10:56:15.819Z
- **filing_id**: DODD-ARCHIVES-01
- **latest_observed_state**: 2026-11-15 PT: filed; superseded by expanded all-records request
- **production_tracker**: 

```json
{
 "appeals": [],
 "coverage_review": "pending_actual_production",
 "determination": null,
 "extensions": [],
 "fees_authorized_usd": 0,
 "fees_estimate": null,
 "production_batches": [],
 "withholdings": []
}
```

- **provenance**: 

```json
[
 {
  "locator": "Receipt audit row 144; exact text row 203",
  "source_id": "sha256:2b54f62cc82d0501264f99ac0b1178dffab1707647caa6f1ec33070a2ccf5133"
 },
 {
  "locator": "cf:01a1e110-1190-7aac-b92c-d9905654c946",
  "observed_at": "2026-11-16",
  "source_id": "https://miscsubjects.com/api/email/box/outbox"
 }
]
```

- **provider_message_id**: 01a1e110-1190-7aac-b92c-d9905654c946
- **recipient**: Reference@sos.ca.gov
- **relations**: 

```json
[
 {
  "evidence": "Retained original ledger cells",
  "relation": "sourced_from",
  "to": "sha256:2b54f62cc82d0501264f99ac0b1178dffab1707647caa6f1ec33070a2ccf5133"
 },
 {
  "evidence": "sha256:2b54f62cc82d0501264f99ac0b1178dffab1707647caa6f1ec33070a2ccf5133",
  "relation": "in_case",
  "to": "pedroza-graph"
 },
 {
  "evidence": "Reconciliation of existing requests, not a new send",
  "relation": "about",
  "to": "task:napa-countywide-records-acquisition-2026-11-16"
 }
]
```

- **request_label_kind**: requester_reference
- **request_text**: 

```
Records request — Bill Dodd legislative and public-service archives [DODD-ARCHIVES-01]

Dear California State Archives Reference Desk:

I request access to existing public archival records concerning Bill Dodd (William Dodd), former Napa County supervisor, Assembly District 4 member (2014–2016), and Senate District 3 member (2016–2024). Please treat this as a reference/access request and, for agency administrative records, a California Public Records Act request.

Please provide the existing collection descriptions, accession and transfer registers, finding aids, box/folder lists, catalog entries and access/restriction instruments identifying: (1) Dodd's member and district-office papers; (2) files for bills he authored, coauthored or carried, including bill histories, sponsors, support/opposition, testimony, analyses, amendments and enrolled-bill records; (3) records of committees he chaired or served on, including Governmental Organization, Agriculture, Transportation, Energy/Utilities/Communications, Revenue/Taxation, Business/Professions, Insurance, the wine-industry select committee and Delta Caucus; and (4) transferred Napa County or regional-agency records documenting his service. The period is January 1, 1998 through November 15, 2026, including later accession/retention records about earlier service.

Please provide copies of already digitized, accessible responsive files and identify the collection, series, accession, box and folder identifiers for undigitized material so specific reproduction orders can follow. Please also provide existing transfer agreements, donor restrictions, access-opening dates, retention schedules, disposition authorizations and inventories concerning Dodd records. If Dodd collections have not been transferred, please identify the originating or successor custodian if known. I am requesting existing records and indexes, not that staff create a new historical study or perform unlimited document-by-document research.

Please include any indexed or identifiable official-business correspondence or meeting records involving Dodd and Alfredo Pedroza, Michael Alan Murray, or Jesus Llamas, and any records of introductions, appointments, recommendations, shared projects or contracts; these names are search leads, not assertions of wrongdoing or of common identity with similarly named people.

Please provide electronic records in their existing formats with associated identifiers and dates; exact download links are welcome for material already public. Please identify any withheld portions and the legal or collection restriction relied on, and release accessible portions in stages. Please advise before incurring any charge; I do not authorize paid duplication, certification or research. Please acknowledge this request and provide a reference number.

Cyrus Massoumi
[requester email]
```

- **request_text_sha256**: 422ffeab05008413bf72a0555ec45c214bdd4fd7c61694deb7cd9abd9a391f94
- **return_state**: production_not_established_by_ledger
- **scope_status**: Exact historical request wording retained; all-records person-specific scope does not establish countywide category coverage
- **submission_state**: provider_sent_verified
- **submitted_at**: 2026-11-15T21:14:33.260Z
- **superseded**: `true`
- **tracking_id_build**: es_b93c528f1ae2e368c265
- **visibility**: public

## Links out (this → other)

**about** (1)

- [Napa County historical decision inventory and adversarial records audit](../task/task-napa-countywide-records-acquisition-2026-11-16-faee2f8f.md) `task:napa-countywide-records-acquisition-2026-11-16`

**in_case** (1)

- [Pedroza / Pedroxa investigation — Murray and Pedroza, canonical evidence and source graph](../graph/pedroza-graph-4dca0885.md) `pedroza-graph`


## Links in (other → this)

**related_to** (1)

- [Napa countywide records acquisition:48-category coverage matrix](../document/17/document-napa-countywide-coverage-matrix-20261116-17ad103b.md) `document:napa-countywide-coverage-matrix-20261116`


## Edit history

- 2026-12-03T10:47:17.199Z edit: Remove the requester's own e-mail address from the public projection (owner decision 2026-12-02). Message ids and dates are kept; the address is replaced with [requester email].
