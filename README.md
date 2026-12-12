# Pedroza / Napa public graph

This repository is a complete, plain-text copy of the public part of the Pedroza / Napa graph: every public object, every relationship between public objects, and every identity alias, as published by miscsubjects.com. The graph maps the official decisions of Alfredo Pedroza (Napa County Board of Supervisors) and the people, companies, contributions, contracts, licenses, parcels, public-records requests and agency releases around them. Each record carries the source it came from.

**Not technical? Read [GUIDE.md](GUIDE.md) first.** It explains in plain language what this is, what it can find and how to use it.

The same data comes in three forms. Use whichever suits you:

1. **[graph/](graph/README.md)**: one Markdown page and one JSON file per object, linked to each other. Click through it on GitHub like a wiki; programs fetch the same files as a read-only web API.
2. **One JSON file** with everything, which explains itself at the top: https://github.com/massoumicyrus/pedroza-open-graph/releases/latest/download/pedroza-graph.json.gz
3. **[data/](data/)**: one line per record, one file per type, for search tools, spreadsheets and databases; plus a SQLite database in the release.

No account, key or password is needed to read or query anything here. Everything below works with the files in this repository alone. The website is not required.

## 1. Version of this copy

| Field | Value |
|---|---|
| Dataset revision (frozen partitions) | `2f6ed0c247e86b38de965ab61a751cf8dd88647a6b6416d84579fda864e0beb0` |
| Live revision (edits on top) | `4908` |
| Store head written at | `2026-11-21T03:11:59.957Z` |
| Public objects | 227,615 |
| Public relationships (edges) | 495,807 |
| Identity aliases | 5,049 |
| Objects withheld (marked private, or deleted) | 632,205 |
| Root object | `ENT-PERSON-PEDROZA` (Alfredo Pedroza) |

Each change to the graph produces a new commit. `git log` is the history of the graph. `MANIFEST.sha256` lists the SHA-256 of every data file in this commit.

## 2. How to get it

Any one of these:

```
git clone https://github.com/massoumicyrus/pedroza-open-graph.git
```

- Zip of everything: https://github.com/massoumicyrus/pedroza-open-graph/archive/refs/heads/main.zip
- One file, as plain text: `https://raw.githubusercontent.com/massoumicyrus/pedroza-open-graph/main/<path>` (for example `https://raw.githubusercontent.com/massoumicyrus/pedroza-open-graph/main/data/objects/hypothesis.jsonl`)
- The same data as one SQLite database: https://github.com/massoumicyrus/pedroza-open-graph/releases/latest/download/pedroza.sqlite.gz

## 3. How to read it

Every data file is UTF-8 text. `.jsonl` files hold one JSON record per line. `index.tsv` is a tab-separated list of every object (id, type, name). Open any of them in a text editor, or search them:

```
# every object whose name mentions Walt Ranch
grep -i "walt ranch" data/index.tsv

# the full record of one object
grep -h '"id":"ENT-PERSON-PEDROZA"' data/objects/*.jsonl

# every relationship that starts or ends at that object
grep -h '"ENT-PERSON-PEDROZA"' data/edges.*.jsonl

# pretty-print a whole type
jq . data/objects/hypothesis.jsonl
```

## 4. How to query it

SQLite (download the database from the link in section 2, then `gunzip pedroza.sqlite.gz`):

```
sqlite3 pedroza.sqlite
-- tables: objects(id, type, name, json), edges(id, "from", relation, "to", json), aliases(alias_id, canonical_id)
select type, count(*) from objects group by type order by 2 desc;
select relation, "to" from edges where "from" = 'ENT-PERSON-PEDROZA';
select id, json_extract(json, '$.props.statement') from objects where type = 'hypothesis';
```

DuckDB, straight from GitHub with nothing downloaded first:

```
select * from read_json_auto('https://raw.githubusercontent.com/massoumicyrus/pedroza-open-graph/main/data/objects/decision.jsonl') limit 20;
select relation, count(*) from read_json_auto('https://raw.githubusercontent.com/massoumicyrus/pedroza-open-graph/main/data/edges.part-001.jsonl') group by 1 order by 2 desc;
```

Python, with nothing installed:

```
import json, glob
objs = {}
for f in glob.glob('data/objects/*.jsonl'):
    for line in open(f):
        o = json.loads(line); objs[o["id"]] = o
edges = [json.loads(l) for f in sorted(glob.glob('data/edges.*.jsonl')) for l in open(f)]
```

## 5. Files

| Path | Contents |
|---|---|
| `data/objects/<type>.jsonl` | Every public object of that type, one per line, sorted by id. Large types are split into `<type>.part-NNN.jsonl` files of at most 45 MB. |
| `data/edges.part-NNN.jsonl` | Every public relationship, one per line. |
| `data/aliases.jsonl` | Other ids that name the same thing as a canonical object, with the evidence for the match. |
| `data/index.tsv` | One line per object: id, type, name. |
| `data/contract.json` | Counts per type and relation, file list, and the graph's own coverage and verification statements. |
| `MANIFEST.sha256` | SHA-256 of every file under `data/`. Check with `shasum -a 256 -c MANIFEST.sha256`. |
| `tools/export.py` | The program that produced `data/` from the build's store. |
| `graph/` | The same objects as linked Markdown + JSON pages; see graph/README.md. |
| `GUIDE.md` | Plain-language guide. |
| `CONTRACTS.md` | 44 REST calls, least to most complex, each with the exact request and its live reply; contracts/sheet.gs runs them from a Google Sheet |
| `sources/` | Copies of records agencies released for the graph's records requests (Form 700s, the FPPC advice chain, the Walt Ranch grant file, a Cal-Access extract). Each is the `public_copy` of a `doc:<sha256>` object; check with `cd sources && shasum -a 256 -c SHA256SUMS`. See sources/README.md. |
| `tools/tree.py`, `tools/blob.py` | Programs that write `graph/` and the single JSON file. |
| `tools/readme.py` | The program that wrote this README from `data/contract.json`. |

## 6. Record shapes

**Object.** Always has `id` and `type`. Usually `name`, `visibility` (always `public` here), and some of: `text` (a statement), `quote` (exact source words), `src` or `source_ids` (where it came from), `provenance` (list of `{source_id, locator, evidence}`), `evidence_status`, `observed_at`, `created_at`, `history` (edits, with the reason and the hash of the version before; the earlier full copies are not published). Other fields depend on the type.

**Edge.** `{id, from, relation, to, evidence_status, provenance}`. `from` and `to` are object ids. Every `from` and `to` in this copy is an object in `data/objects/`.

**Alias.** `{alias_id, canonical_id, identity_evidence}`. When a source used a different id or spelling for something already in the graph, the source id is kept here and points to the one canonical object. Names are never merged on spelling alone; `identity_evidence` states the basis.

**`fact:` ids** are the first 16 hex characters of SHA-256(source URL + exact quote). The same quote from the same source always has the same id.

**`evidence_status`** says how strongly a record is supported. Common values: `verified_primary_source` (checked against the original public document), `source_record` / `source_reported` (copied as the source states it, not independently checked), `owner_submitted` (entered by the graph's maintainer, with its evidence link). Read it before relying on a record.

## 7. What the graph claims and does not claim

- `hypothesis` objects (9) are open questions, not findings. Each of three investigative paths has three alternative readings (`conflict`, `disclosed-interest`, `ordinary-course`), stored in `props.statement`. They are competing explanations, not exclusive ones: more than one can be partly true. The graph does not say which is true.
- `pattern` objects (2) describe a measured arrangement in the records (for example contributions at exactly the county limit). They state their own explanation and limits.
- Most objects are evidence plumbing, not real-world things: `source_observation` (a row or record read from a source), `source_value` (the cell values of a row) and `fact` (one sourced statement) are about 86% of all objects.
- Types are the labels the sources used and are not merged: `organization`, `org`, `company` and `business` overlap, as do several place/project labels. Search across them.
- Historical source assertions are kept with their source; they are not re-verified by being here.
- Objects marked private by the maintainer, and deleted objects, are not in this copy. An edge appears only when both of its ends are public.

Coverage the graph itself states it cannot prove (from `data/contract.json`, `coverage.unresolved`):

- `workspace-graph-rows` (missing_source_bytes): The totality inventory reports separate workspace graph and staging volumes. Those source files do not appear in the authenticated build workspace searches for napa-graph or pedroza, checked Google Cloud Storage prefixes, connected Drive name searches, or the named checkout. Their inventory rows are available. The underlying workspace datasets and any unlisted sources elsewhere cannot be declared included.
- `original-request-wording` (not_recovered_from_available_sources): 28 entries in the request packet are labeled scope summaries rather than submitted text. A receipt is not request wording. Separate first-hand sent-email text and agency evidence are surfaced where a matching message was available.
- `unreleased-or-unlinked-documents` (not_observed): The release corpus covers all 29 documents enumerated by five retrieved Napa County release notices. Other public links and documents in prior source logs are not all reopened here. This is not evidence that an unobserved response or document does not exist.
- `sheet-metadata` (not_in_snapshot): Workbooks capture unformatted cell values, tab names, and row locations. Formatting, comments, link chips/notes, and formulas as distinct editable objects are not embedded. Formula output is captured as returned by Google Sheets.
- `source-binaries` (separate_source_artifacts): The 29 earlier county releases were re-retrieved and verified against the prior fingerprints. Twenty-eight are embedded as original binary containers. The public-safety call record retains its document fingerprint, locator and privacy-filtered representation. Other independently identified records can have locators only as noted in their inventory.
- `source-text-redactions` (intentional_omission): Access URLs and private contact or street details were filtered. One unrelated Sonoma Sheriff tab was excluded. Historical allegations remain attributed to their sources, and proposed leads and claims are not promoted.
- `murray-fleet-original-bodies` (missing_source_bytes): The workbook now enumerates 742 reported file paths and sizes, including 61 from its later search wave. Until the underlying workspace is available, these entries describe its inventory, not independently recovered files. Original agency and other sources recovered separately are linked under documents.
- `murray-current-source-materials` (partial_originals): The original state Form 410s, the redacted county filing copies, the county waste audit, the Sonoma proposal, and four other public PDFs are embedded. The appointment HTML is linked. Additional unproduced Form 700s, invoices, emails, and fleet binaries are separately identified.
- `murray-followup-pending-records` (partial_originals): City and County production is pending. CalRecycle and DFPI received emailed requests, with their formal case numbers pending. The superior court civil search remains unfiled because electronic access requires CAPTCHA and staff search requires a payment card. Private books and conditional leads remain in the inventory.

## 8. Where to start

- `ENT-PERSON-PEDROZA` in `data/objects/person.jsonl`, then its edges.
- `data/objects/hypothesis.jsonl` and `data/objects/pattern.jsonl`: the questions the graph is built to answer.
- `data/objects/decision.jsonl` and `data/objects/matter.jsonl`: board decisions and the countywide decision list; vote edges are `vote_aye`, `moved_by`, `seconded_by`, `voted_aye_on`, `decided_by_board_incl`.
- `data/objects/donor.jsonl`, `committee.jsonl`, edges `contributed_to` / `donated_to`: campaign money.
- `data/objects/public_records_request.jsonl`, `agency_release_notice.jsonl`, `released_agency_document.jsonl`, `agency_production.jsonl`: what was asked of agencies and what they returned.
- `source_content` objects hold retained source documents; `value.data` is base64 and `value.media_type` says what it decodes to.

## 9. The live graph (optional)

The same graph is served, read-only and without credentials, at miscsubjects.com. It may be rate-limited (HTTP 429) when busy; this repository is the copy that does not depend on that server.

```
GET https://miscsubjects.com/graph/pedroza.json                       counts, vocabulary, rules
GET https://miscsubjects.com/graph/object.json?id=<url-encoded id>    one object
GET https://miscsubjects.com/graph/query.json?q=<url-encoded JSON>    query: {"graph":"pedroza","type":..,"q":..,"where":..,"limit":1-200,"offset":..}
POST https://miscsubjects.com/api/graph/walk                          {"id":..,"depth":0-20,"direction":"in|out|both","limit":<=200}
GET https://miscsubjects.com/graph/pedroza.txt?view=all               the whole public graph as one text file
GET https://miscsubjects.com/graph/canvas?root=ENT-PERSON-PEDROZA     visual browser
```

## 10. How this copy is updated

New records and agency releases are added to the graph at miscsubjects.com; then `tools/export.py` downloads the store, applies the public rule (section 7), rewrites `data/`, `MANIFEST.sha256` and this README, and the result is committed here and the SQLite file attached to a new release. Only the maintainer can write to the graph; readers never need a key.

## 11. Counts

Objects by type (176 types):

| Type | Objects | File(s) |
|---|---:|---|
| `source_observation` | 140,727 | `objects/source_observation.part-001.jsonl`, `objects/source_observation.part-002.jsonl`, `objects/source_observation.part-003.jsonl`, `objects/source_observation.part-004.jsonl`, `objects/source_observation.part-005.jsonl`, `objects/source_observation.part-006.jsonl`, `objects/source_observation.part-007.jsonl` |
| `fact` | 32,605 | `objects/fact.jsonl` |
| `source_value` | 23,185 | `objects/source_value.jsonl` |
| `matter` | 10,898 | `objects/matter.jsonl` |
| `source_link_cited_by_workbook` | 4,867 | `objects/source_link_cited_by_workbook.jsonl` |
| `license` | 2,257 | `objects/license.jsonl` |
| `document` | 2,244 | `objects/document.jsonl` |
| `person` | 1,823 | `objects/person.jsonl` |
| `source_content` | 1,424 | `objects/source_content.part-001.jsonl`, `objects/source_content.part-002.jsonl`, `objects/source_content.part-003.jsonl` |
| `organization` | 1,278 | `objects/organization.jsonl` |
| `site` | 672 | `objects/site.jsonl` |
| `entity` | 646 | `objects/entity.jsonl` |
| `decision` | 555 | `objects/decision.jsonl` |
| `thing` | 523 | `objects/thing.jsonl` |
| `public_records_request` | 394 | `objects/public_records_request.jsonl` |
| `protocol_task` | 305 | `objects/protocol_task.jsonl` |
| `sheet_reported_task` | 288 | `objects/sheet_reported_task.jsonl` |
| `company` | 282 | `objects/company.jsonl` |
| `business` | 278 | `objects/business.jsonl` |
| `donor` | 209 | `objects/donor.jsonl` |
| `proposed_evidence_acquisition` | 183 | `objects/proposed_evidence_acquisition.jsonl` |
| `parcel` | 161 | `objects/parcel.jsonl` |
| `gmail_message` | 155 | `objects/gmail_message.jsonl` |
| `web_page` | 132 | `objects/web_page.jsonl` |
| `records-demand` | 127 | `objects/records_demand.jsonl` |
| `agency` | 112 | `objects/agency.jsonl` |
| `agency_submission_receipt` | 81 | `objects/agency_submission_receipt.jsonl` |
| `outbound_message` | 66 | `objects/outbound_message.jsonl` |
| `records-custodian` | 60 | `objects/records_custodian.jsonl` |
| `released_agency_document` | 55 | `objects/released_agency_document.jsonl` |
| `place` | 52 | `objects/place.jsonl` |
| `org` | 51 | `objects/org.jsonl` |
| `sheet_tab` | 48 | `objects/sheet_tab.jsonl` |
| `agency_request_update` | 45 | `objects/agency_request_update.jsonl` |
| `property` | 45 | `objects/property.jsonl` |
| `project` | 44 | `objects/project.jsonl` |
| `contract` | 43 | `objects/contract.jsonl` |
| `agency_release_notice` | 42 | `objects/agency_release_notice.jsonl` |
| `committee` | 27 | `objects/committee.jsonl` |
| `article` | 25 | `objects/article.jsonl` |
| `operator` | 25 | `objects/operator.jsonl` |
| `facility` | 24 | `objects/facility.jsonl` |
| `case` | 22 | `objects/case.jsonl` |
| `event` | 22 | `objects/event.jsonl` |
| `native_task` | 21 | `objects/native_task.jsonl` |
| `official_custodian` | 20 | `objects/official_custodian.jsonl` |
| `task` | 19 | `objects/task.jsonl` |
| `agency_closure_notice` | 18 | `objects/agency_closure_notice.jsonl` |
| `water_right` | 18 | `objects/water_right.jsonl` |
| `resolution-task` | 16 | `objects/resolution_task.jsonl` |
| `firm` | 15 | `objects/firm.jsonl` |
| `ontology` | 15 | `objects/ontology.jsonl` |
| `permit` | 15 | `objects/permit.jsonl` |
| `address-cluster` | 12 | `objects/address_cluster.jsonl` |
| `google_workbook` | 12 | `objects/google_workbook.jsonl` |
| `production` | 12 | `objects/production.jsonl` |
| `statement` | 12 | `objects/statement.jsonl` |
| `correspondence` | 11 | `objects/correspondence.jsonl` |
| `official_public_source` | 11 | `objects/official_public_source.jsonl` |
| `trust` | 11 | `objects/trust.jsonl` |
| `instrument` | 10 | `objects/instrument.jsonl` |
| `law/policy` | 10 | `objects/law_policy.jsonl` |
| `secured-party` | 10 | `objects/secured_party.jsonl` |
| `hypothesis` | 9 | `objects/hypothesis.jsonl` |
| `media outlet` | 8 | `objects/media_outlet.jsonl` |
| `intermediary` | 7 | `objects/intermediary.jsonl` |
| `law` | 7 | `objects/law.jsonl` |
| `federal-award` | 6 | `objects/federal_award.jsonl` |
| `government_body` | 6 | `objects/government_body.jsonl` |
| `grand-jury-term` | 6 | `objects/grand_jury_term.jsonl` |
| `parcel_area` | 6 | `objects/parcel_area.jsonl` |
| `ballot measure` | 5 | `objects/ballot_measure.jsonl` |
| `category` | 5 | `objects/category.jsonl` |
| `county-agreement` | 5 | `objects/county_agreement.jsonl` |
| `public_office` | 5 | `objects/public_office.jsonl` |
| `winery` | 5 | `objects/winery.jsonl` |
| `agreement` | 4 | `objects/agreement.jsonl` |
| `place/resource` | 4 | `objects/place_resource.jsonl` |
| `property/business` | 4 | `objects/property_business.jsonl` |
| `story` | 4 | `objects/story.jsonl` |
| `thread_reply_or_forward` | 4 | `objects/thread_reply_or_forward.jsonl` |
| `agency_generic_auto_acknowledgment` | 3 | `objects/agency_generic_auto_acknowledgment.jsonl` |
| `contract-chain` | 3 | `objects/contract_chain.jsonl` |
| `county-department` | 3 | `objects/county_department.jsonl` |
| `county-office` | 3 | `objects/county_office.jsonl` |
| `material-path` | 3 | `objects/material_path.jsonl` |
| `media` | 3 | `objects/media.jsonl` |
| `place/facility` | 3 | `objects/place_facility.jsonl` |
| `place/policy` | 3 | `objects/place_policy.jsonl` |
| `registered-agent` | 3 | `objects/registered_agent.jsonl` |
| `role` | 3 | `objects/role.jsonl` |
| `session-cluster` | 3 | `objects/session_cluster.jsonl` |
| `subpoena` | 3 | `objects/subpoena.jsonl` |
| `temporal-cluster` | 3 | `objects/temporal_cluster.jsonl` |
| `agency/court` | 2 | `objects/agency_court.jsonl` |
| `agency_production` | 2 | `objects/agency_production.jsonl` |
| `board-action` | 2 | `objects/board_action.jsonl` |
| `complaint` | 2 | `objects/complaint.jsonl` |
| `contact` | 2 | `objects/contact.jsonl` |
| `development project` | 2 | `objects/development_project.jsonl` |
| `family` | 2 | `objects/family.jsonl` |
| `graph` | 2 | `objects/graph.jsonl` |
| `investigation` | 2 | `objects/investigation.jsonl` |
| `nonprofit` | 2 | `objects/nonprofit.jsonl` |
| `office` | 2 | `objects/office.jsonl` |
| `outlet` | 2 | `objects/outlet.jsonl` |
| `pac` | 2 | `objects/pac.jsonl` |
| `pattern` | 2 | `objects/pattern.jsonl` |
| `people` | 2 | `objects/people.jsonl` |
| `platform` | 2 | `objects/platform.jsonl` |
| `settlement` | 2 | `objects/settlement.jsonl` |
| `state-award` | 2 | `objects/state_award.jsonl` |
| `website` | 2 | `objects/website.jsonl` |
| `address` | 1 | `objects/address.jsonl` |
| `agency/person` | 1 | `objects/agency_person.jsonl` |
| `agency/program` | 1 | `objects/agency_program.jsonl` |
| `agency_acknowledgment_with_tracking_number` | 1 | `objects/agency_acknowledgment_with_tracking_number.jsonl` |
| `agent` | 1 | `objects/agent.jsonl` |
| `award` | 1 | `objects/award.jsonl` |
| `ballot initiative` | 1 | `objects/ballot_initiative.jsonl` |
| `ballot measures` | 1 | `objects/ballot_measures.jsonl` |
| `board` | 1 | `objects/board.jsonl` |
| `body` | 1 | `objects/body.jsonl` |
| `brand` | 1 | `objects/brand.jsonl` |
| `business-name` | 1 | `objects/business_name.jsonl` |
| `business/place` | 1 | `objects/business_place.jsonl` |
| `canonical_article_revision` | 1 | `objects/canonical_article_revision.jsonl` |
| `city` | 1 | `objects/city.jsonl` |
| `cluster` | 1 | `objects/cluster.jsonl` |
| `company/project` | 1 | `objects/company_project.jsonl` |
| `comparison-set` | 1 | `objects/comparison_set.jsonl` |
| `county staff` | 1 | `objects/county_staff.jsonl` |
| `county-agency` | 1 | `objects/county_agency.jsonl` |
| `court-case` | 1 | `objects/court_case.jsonl` |
| `database` | 1 | `objects/database.jsonl` |
| `discarded-dose account of person` | 1 | `objects/discarded_dose_account_of_person.jsonl` |
| `documentary` | 1 | `objects/documentary.jsonl` |
| `dose to person` | 1 | `objects/dose_to_person.jsonl` |
| `enforcement-order` | 1 | `objects/enforcement_order.jsonl` |
| `facility/place` | 1 | `objects/facility_place.jsonl` |
| `family/company` | 1 | `objects/family_company.jsonl` |
| `federal-payments` | 1 | `objects/federal_payments.jsonl` |
| `government body` | 1 | `objects/government_body.jsonl` |
| `historical_author_note` | 1 | `objects/historical_author_note.jsonl` |
| `historical_person_export_attachment` | 1 | `objects/historical_person_export_attachment.jsonl` |
| `historical_private_note` | 1 | `objects/historical_private_note.jsonl` |
| `inc` | 1 | `objects/inc.jsonl` |
| `item` | 1 | `objects/item.jsonl` |
| `law-firm` | 1 | `objects/law_firm.jsonl` |
| `legal body` | 1 | `objects/legal_body.jsonl` |
| `litigation` | 1 | `objects/litigation.jsonl` |
| `lp` | 1 | `objects/lp.jsonl` |
| `name` | 1 | `objects/name.jsonl` |
| `native_task_api` | 1 | `objects/native_task_api.jsonl` |
| `native_task_receipt` | 1 | `objects/native_task_receipt.jsonl` |
| `organization/website` | 1 | `objects/organization_website.jsonl` |
| `organizer` | 1 | `objects/organizer.jsonl` |
| `other` | 1 | `objects/other.jsonl` |
| `personnel-litigation` | 1 | `objects/personnel_litigation.jsonl` |
| `personnel-settlement` | 1 | `objects/personnel_settlement.jsonl` |
| `policy` | 1 | `objects/policy.jsonl` |
| `private_historical_handoff` | 1 | `objects/private_historical_handoff.jsonl` |
| `procedural-defect` | 1 | `objects/procedural_defect.jsonl` |
| `process` | 1 | `objects/process.jsonl` |
| `public_article_snapshot` | 1 | `objects/public_article_snapshot.jsonl` |
| `recall-effort` | 1 | `objects/recall_effort.jsonl` |
| `report` | 1 | `objects/report.jsonl` |
| `request_text_packet` | 1 | `objects/request_text_packet.jsonl` |
| `session` | 1 | `objects/session.jsonl` |
| `special-district` | 1 | `objects/special_district.jsonl` |
| `state` | 1 | `objects/state.jsonl` |
| `task_receipt` | 1 | `objects/task_receipt.jsonl` |
| `tool` | 1 | `objects/tool.jsonl` |
| `winery project` | 1 | `objects/winery_project.jsonl` |
| `working_protocol_specification` | 1 | `objects/working_protocol_specification.jsonl` |
| `zoning designation` | 1 | `objects/zoning_designation.jsonl` |

Relationships by relation (1601 relations; those with 10 or more shown, all are in `data/contract.json`):

| Relation | Edges |
|---|---:|
| `sourced_from` | 186,915 |
| `in_case` | 154,348 |
| `about` | 60,619 |
| `has_value` | 42,839 |
| `decided_by_board_incl` | 10,793 |
| `vote_aye` | 7,883 |
| `moved_by` | 3,073 |
| `moved` | 3,072 |
| `seconded` | 3,071 |
| `seconded_by` | 3,071 |
| `voted` | 2,885 |
| `holds_license` | 2,338 |
| `benefited_from` | 2,316 |
| `source_content` | 1,893 |
| `classified_as` | 1,308 |
| `voted_aye_on` | 1,054 |
| `operates_site_under_calag_permit` | 723 |
| `officer_of` | 558 |
| `member_of` | 379 |
| `contributed_to` | 360 |
| `related_to` | 340 |
| `registered_agent_of` | 298 |
| `represented_in_protocol_task` | 288 |
| `adjacent_to_gis_touches` | 271 |
| `donated_to` | 257 |
| `filing_addresses_proposed_acquisition` | 244 |
| `contributed` | 233 |
| `correspondence_for_request` | 229 |
| `payee_as_reported` | 228 |
| `payer_as_reported` | 228 |
| `addressed_to_custodian` | 191 |
| `temporal_proximity_90d` | 127 |
| `document_released_for_request` | 126 |
| `vote_absent` | 120 |
| `subject_of_case_request` | 98 |
| `names_item` | 80 |
| `announces_release_of` | 75 |
| `candidate_scope_overlap` | 68 |
| `member_of_census_set` | 61 |
| `recused_on` | 51 |
| `fee_owner_from_2023-05-31` | 35 |
| `released_for` | 33 |
| `vote_excused` | 30 |
| `awarded_to` | 29 |
| `decided_by` | 28 |
| `owns` | 28 |
| `has_attachment` | 26 |
| `has_case_task` | 25 |
| `vote_recused` | 22 |
| `filed_with` | 21 |
| `linked_to_native_task` | 21 |
| `treasurer_of` | 18 |
| `holder_2015_buyer_of` | 17 |
| `identity_candidate` | 17 |
| `involved_in` | 17 |
| `paid` | 17 |
| `recipient` | 17 |
| `flagged_for_resolution` | 16 |
| `co-founder` | 15 |
| `contributed_nonmonetary_to` | 14 |
| `owned_by` | 14 |
| `consulted_for` | 13 |
| `employed_by` | 13 |
| `holds` | 13 |
| `recused_from` | 13 |
| `subsidiary_of` | 13 |
| `williamson_act_layer_record` | 13 |
| `contains` | 11 |
| `employs_lobbying_firm` | 11 |
| `named_in` | 11 |
| `owner` | 11 |
| `purchased` | 11 |
| `represented` | 11 |
| `contracted_with` | 10 |
| `manager_of` | 10 |
| `spouse_of` | 10 |

## 12. Complaints

Unsigned drafts of two complaints to the Fair Political Practices Commission, published December 5, 2026 before filing, are in [`complaints/2026-12-05/`](complaints/2026-12-05/). The live pages are https://miscsubjects.com/a/pedroza-fppc-complaint-draft and https://miscsubjects.com/a/murray-fppc-complaint-draft. Statements marked "on information and belief" are allegations; nothing there is an agency finding.

## 13. License and use

The records are public records and published sources, organised by the maintainer. Use, quote and republish them freely; cite the record id and its `src` / `provenance` so others can check the original.
