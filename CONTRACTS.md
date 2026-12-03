# Every REST contract, run live

Each call to the Pedroza / Napa graph and to articles on miscsubjects.com: the exact request, and the reply it returned when it was run. Ordered from least to most complex. The same list as a Google Sheet that can run each row without code is described at the end.

## How it works

- Every row below is one HTTP call to the Pedroza / Napa graph or to the articles on miscsubjects.com, ordered from least to most complex (LEVEL 1 to 6).
- Column A is the call, exactly as sent: method, url, headers, body. Column B is the reply it returned when it was run live (status, time, when, then the body).
- Anything that can send HTTP can make these calls: a browser address bar (GET rows), curl (column G), this sheet (menu Contracts > Run selected row), any programming language, any AI tool with web access.
- Levels 1-4 read. They need no account and no key. Level 1 reads files on GitHub and keeps working even if miscsubjects.com is down.
- Levels 5-6 write. They need the owner key in header x-terminal-key. In this sheet the key is written {{KEY}}; the sheet fills it in from Contracts > Set owner key (kept in your Google user settings, never in a cell). In curl it is $MISC_KEY.
- Changing anything that exists needs header if-match = the hash you got when you last read it. If someone changed it since, the reply is 412 with the current hash: read again, then resend. Nothing is ever overwritten blindly.
- {{row:N.path}} in a call means: take that value from the reply of call N (for example {{row:24.object.hash}} = the hash returned by call 24). The sheet fills these in when you run a row; curl shows the value used in the live run.
- Long lists come in pages. A reply with "next" gives the exact body for the next page; send it unchanged. next = null means you have everything.
- Status codes: 200 ok, 201 created, 401 key missing or wrong, 404 no such id, 409 already exists or the graph changed under a page cursor (start the list again), 412 stale hash, 429/503 busy (wait and retry).
- Every object says where it came from (src, source_ids, provenance) and how well it is supported (evidence_status). Read those before relying on a record.

## Levels

| Level | What | Calls |
|---|---|---|
| 1 | Read a file. No key, no server: GitHub serves the published copy. Never goes down with the site. | 1–5 |
| 2 | Read one thing from the live site by its address. No key. | 6–10 |
| 3 | Search: send a question as JSON, get matching objects. No key. | 11–15 |
| 4 | Follow links, filter, page through results, chain one answer into the next call. No key. | 16–20 |
| 5 | Change the graph. Owner key required; every change to an existing object must send the hash you last read (If-Match). | 21–30 |
| 6 | Write, change, publish and delete articles on miscsubjects.com. Owner key required; same hash rule. | 31–44 |

## Summary of the live run

| # | Level | Call | Method | Status | Time | As expected |
|---|---|---|---|---|---|---|
| [1](#call-1) | 1 | Plain-language guide | GET | 200 | 0.2 s | yes |
| [2](#call-2) | 1 | Machine contract of the published copy | GET | 200 | 0.3 s | yes |
| [3](#call-3) | 1 | Find the file for any id (step 1 of 2) | GET | 200 | 0.3 s | yes |
| [4](#call-4) | 1 | Read one object with all its links (step 2 of 2) | GET | 200 | 0.3 s | yes |
| [5](#call-5) | 1 | List every published version | GET | 200 | 0.4 s | yes |
| [6](#call-6) | 2 | The live self-describing contract | GET | 200 | 18.0 s | yes |
| [7](#call-7) | 2 | One object by id | GET | 200 | 0.8 s | yes |
| [8](#call-8) | 2 | The whole contract as plain text | GET | 200 | 2.1 s | yes |
| [9](#call-9) | 2 | A published article as JSON | GET | 200 | 0.6 s | yes |
| [10](#call-10) | 2 | Schema of an article | GET | 200 | 0.2 s | yes |
| [11](#call-11) | 3 | Search by words | GET | 200 | 84.0 s | yes |
| [12](#call-12) | 3 | Every object of one type | POST | 200 | 10.0 s | yes |
| [13](#call-13) | 3 | Filter on a field | POST | 200 | 8.2 s | yes |
| [14](#call-14) | 3 | Objects linked by one relation | POST | 200 | 1.4 s | yes |
| [15](#call-15) | 3 | Choose which fields come back | POST | 200 | 4.1 s | yes |
| [16](#call-16) | 4 | Walk outward from one object | POST | 200 | 2.1 s | yes |
| [17](#call-17) | 4 | Walk both directions, with evidence | POST | 200 | 3.3 s | yes |
| [18](#call-18) | 4 | First page of a long list | POST | 200 | 8.8 s | yes |
| [19](#call-19) | 4 | Next page (chained from the row above) | POST | 200 | 3.8 s | yes |
| [20](#call-20) | 4 | Read an id found by a search (chained) | GET | 200 | 0.4 s | yes |
| [21](#call-21) | 5 | A write without the key is refused | POST | 401 | 0.4 s | yes |
| [22](#call-22) | 5 | Create a private object | POST | 201 | 5.5 s | yes |
| [23](#call-23) | 5 | Creating the same id again is refused | POST | 409 | 3.8 s | yes |
| [24](#call-24) | 5 | Read it with the key, to get its hash | GET | 200 | 0.3 s | yes |
| [25](#call-25) | 5 | Edit a field | PATCH | 200 | 3.5 s | yes |
| [26](#call-26) | 5 | Edit with an old hash is refused | PATCH | 412 | 2.2 s | yes |
| [27](#call-27) | 5 | Read again for the current hash | GET | 200 | 3.1 s | yes |
| [28](#call-28) | 5 | Move a task to its next state | POST | 200 | 13.2 s | yes |
| [29](#call-29) | 5 | Read again for the current hash | GET | 200 | 3.3 s | yes |
| [30](#call-30) | 5 | Delete (tombstone) | DELETE | 200 | 3.5 s | yes |
| [31](#call-31) | 6 | Article writes without the key are refused | POST | 401 | 0.2 s | yes |
| [32](#call-32) | 6 | Create an article (draft) | POST | 201 | 0.6 s | yes |
| [33](#call-33) | 6 | Read it whole, with its hash | GET | 200 | 0.4 s | yes |
| [34](#call-34) | 6 | Add a paragraph | PATCH | 200 | 0.6 s | yes |
| [35](#call-35) | 6 | Change with an old hash is refused | PATCH | 412 | 0.3 s | yes |
| [36](#call-36) | 6 | Read one piece | GET | 200 | 0.2 s | yes |
| [37](#call-37) | 6 | Check every source quote | POST | 200 | 0.7 s | yes |
| [38](#call-38) | 6 | Read again for the current hash | GET | 200 | 0.3 s | yes |
| [39](#call-39) | 6 | Publish | PATCH | 200 | 0.6 s | yes |
| [40](#call-40) | 6 | Anyone reads the published article as JSON | GET | 200 | 0.3 s | yes |
| [41](#call-41) | 6 | Anyone reads the published page | GET | 200 | 0.4 s | yes |
| [42](#call-42) | 6 | Create a throwaway draft (for the delete call) | POST | 201 | 0.6 s | yes |
| [43](#call-43) | 6 | Read its hash | GET | 200 | 0.3 s | yes |
| [44](#call-44) | 6 | Delete an article | DELETE | 200 | 0.6 s | yes |

## Level 1

Read a file. No key, no server: GitHub serves the published copy. Never goes down with the site.

<a id="call-1"></a>
### 1. Plain-language guide

**Returns:** Markdown text written for non-programmers: what the graph is, what it can find, how to use it.

**Writes:** nothing

**Contract** (as written; `{{…}}` explained above):

```json
{
 "method": "GET",
 "url": "https://raw.githubusercontent.com/massoumicyrus/pedroza-open-graph/main/GUIDE.md",
 "headers": {},
 "body": null
}
```

**curl** (values as sent in the live run):

```bash
curl -sS -X GET https://raw.githubusercontent.com/massoumicyrus/pedroza-open-graph/main/GUIDE.md
```

**Live reply:** HTTP 200, 245 ms, 7810 bytes, text/plain; charset=utf-8, run 2026-12-03T03:58:36+00:00. Expected 200: yes. [Full reply](contracts/replies/01.txt)

```
# Guide: what this is and how to use it

This guide is for people who aren't programmers. The [README](README.md) has the technical details.

## What this is

This is a record of the public business of Alfredo Pedroza, a member of the Napa County Board of Supervisors,
and of everything connected to it. It covers the votes he cast, the people and companies involved, the
campaign money given to his committees, the land, licenses and contracts, and the public-records requests
sent to government agencies along with what those agencies sent back.

It is not an article and it does not reach a verdict. It is the evidence, laid out so that anyone can check it
and draw their own conclusions.

## How it is built

Everything in it is either a **thing** or a **link between two things**.

- A **thing** (called an *object*) can be a person, a company, a board decision, a campaign contribution, a
  parcel of land, a document, a records request, or a single sourced statement (a *fact*).
- A **link** (called an *edge*) says how two things are related. For example: *Pedroza → voted_aye_on → a
  board decision*, *a donor → contributed_to → a campaign committee*, *a fact → about → a company*.

Every object and every link says **where it came from**: the web address, document, spreadsheet row or
agency release it was taken from. It also says **how well it is supported**:

| Label you will see | What it means |
|---|---|
| `verified_primary_source` | Checked against the original public document. |
| `official_source_record` | Copied from an official record (agenda, minutes, filing) as the record states it. |
| `source_record`, `source_reported` | Copied as the source states it. Not checked again. |
| `owner_submitted` | Entered by the person who maintains the graph, with a link to the evidence. |
| `historical_…` | Earlier working notes, kept for context. Treat them as leads, not facts. |

## What it contains (as of the version in the README)

- 227,538 objects and 495,692 links.
- Pedroza's record: about 2,900 recorded votes, plus motions he made or seconded, absences and recusals.
- 10,898 county matters (the countywide list of board decisions) and 555 decisions examined in detail.
- 1,823 people, about 1,900 companies, businesses and organizations, 209 donors, and 26 campaign committees.
- 161 parcels, 2,257 licenses and 43 contracts.
- 391 public-records requests and the agencies' replies, release notices and released documents.
- 54 original documents (53 PDFs and one spre
… (5296 more characters; the full reply is in the file linked in this row)
```

<a id="call-2"></a>
### 2. Machine contract of the published copy

**Returns:** JSON: version, counts per type and relation, the list of files, what is unresolved.

**Writes:** nothing

**Contract** (as written; `{{…}}` explained above):

```json
{
 "method": "GET",
 "url": "https://raw.githubusercontent.com/massoumicyrus/pedroza-open-graph/main/data/contract.json",
 "headers": {},
 "body": null
}
```

**curl** (values as sent in the live run):

```bash
curl -sS -X GET https://raw.githubusercontent.com/massoumicyrus/pedroza-open-graph/main/data/contract.json
```

**Live reply:** HTTP 200, 266 ms, 149109 bytes, text/plain; charset=utf-8, run 2026-12-03T03:58:37+00:00. Expected 200: yes. [Full reply](contracts/replies/02.txt)

```
{
 "alias_files": [
  "aliases.jsonl"
 ],
 "coverage": {
  "acquired_decision_inventory": {
   "batch": "napa-legistar-20261116",
   "clients": {
    "napa": {
     "body": 23,
     "event": 838,
     "event_item": 33584,
     "matter": 7598,
     "office_record": 25,
     "person": 525,
     "rollcall": 2,
     "vote": 1110
    },
    "napacity": {
     "body": 6,
     "event": 641,
     "event_item": 13615,
     "matter": 6242,
     "office_record": 85,
     "person": 276
    }
   },
   "documents": [
    "document:napa-legistar-inventory-2026-11-16",
    "document:napacity-legistar-inventory-2026-11-16"
   ],
   "original_responses": 1429,
   "scope": "Preserved original Legistar source records, not verified permit lifecycle or completed-decision counts",
   "unresolved_reference_count": 15
  },
  "acquired_historical_agenda_inventory": {
   "batch": "napa-agendanet-and-capture-20261116",
   "collections": 28,
   "distinct_original_response_bodies": 626,
   "document": "document:napa-agendanet-inventory-2026-11-16",
   "limits": [
    "Items absent from this archive",
    "Later records in successor systems",
    "Other county and municipal record systems",
    "Underlying attachments and complete case files",
    "Final outcomes, votes, recusals and application lifecycle timestamps absent from the search rows"
   ],
   "query_captures": 633,
   "raw_row_occurrences": 45059,
   "scope": "All agenda items enumerated by the 28 body summaries published in this historical archive, within each declared date range.",
   "source_items": 31212,
   "source_label_variations": [
    {
     "affected_original_ids": [
      344,
      351,
      516,
      517,
      629,
      711,
      933,
      934,
      1007,
      1091,
      1133,
      1145,
      1319,
      1337,
      1371,
      1384,
      1584,
      1614,
      1648,
      2049,
      2132,
      2150,
      2180,
      2183,
      2104,
      2587,
      2656,
      2774,
      2788,
      3196,
      3399,
      3401,
      3614,
      3726,
      3812,
      3824,
      3860,
      3981,
      4080,
      4670,
      4718,
      4719,
      4775,
      4776,
      4945,
      5247,
      5331,
      5655,
      5611,
      5622,
      5730,
      5803,
      6260,
      6299,
      6303,
      6411,
      6517,
      6519,
      6782,
      6784,
      6943,
      6978,
      7374,
      7414,
      7415,
      7978,
      8013,
      8282,
      8386,
      8391,
      8614,
      9027,
      90
… (146544 more characters; the full reply is in the file linked in this row)
```

<a id="call-3"></a>
### 3. Find the file for any id (step 1 of 2)

**Returns:** JSON map {id: path}. The file name is the first 2 hex characters of sha256(id). Here sha256("ENT-PERSON-PEDROZA") starts with "{{sha2:ENT-PERSON-PEDROZA}}".

**Writes:** nothing

**Contract** (as written; `{{…}}` explained above):

```json
{
 "method": "GET",
 "url": "https://raw.githubusercontent.com/massoumicyrus/pedroza-open-graph/main/graph/_lookup/{{sha2:ENT-PERSON-PEDROZA}}.json",
 "headers": {},
 "body": null
}
```

**curl** (values as sent in the live run):

```bash
curl -sS -X GET https://raw.githubusercontent.com/massoumicyrus/pedroza-open-graph/main/graph/_lookup/de.json
```

**Live reply:** HTTP 200, 286 ms, 147922 bytes, text/plain; charset=utf-8, run 2026-12-03T03:58:37+00:00. Expected 200: yes. [Full reply](contracts/replies/03.txt)

```
{
 "ENT-PERSON-PEDROZA": "graph/person/de/ent-person-pedroza-ded5664a.json",
 "OVR-247": "graph/entity/ovr-247-de46c72f.json",
 "acquisition:G064": "graph/proposed_evidence_acquisition/acquisition-g064-dee4fc37.json",
 "agency:city-of-napa + agency:napa-bos": "graph/agency/agency-city-of-napa-agency-napa-bos-defbbbc6.json",
 "business:mothers-tacos": "graph/business/business-mothers-tacos-ded7fd92.json",
 "case:doj-antitrust-subpoena-napa-pw-2023-12-07": "graph/case/case-doj-antitrust-subpoena-napa-pw-2023-12-07-de91dba6.json",
 "company:kg-planning-partners": "graph/org/org-kg-planning-partners-ff37b37a.json",
 "company:pestoni-family-estate-winery": "graph/company/company-pestoni-family-estate-winery-dea9b611.json",
 "correspondence:gmail:1a1d6a8881db7e6f": "graph/agency_request_update/correspondence-gmail-1a1d6a8881db7e6f-ded6cfd0.json",
 "dec-2012-12-04-napa-hist-8171": "graph/matter/c6/matter-2012-12-04-hist-8171-bad9a4b8-c6b8c3ce.json",
 "dec-2013-06-18-napa-hist-9105": "graph/matter/87/matter-2013-06-18-hist-9105-7b083fb0-87f566db.json",
 "dec-2018-10-17-nvta-18-1138": "graph/decision/dec-2018-10-17-nvta-18-1138-de5e27da.json",
 "dec-2018-10-24-mtc-18-0823": "graph/decision/dec-2018-10-24-mtc-18-0823-de625ff2.json",
 "dec-2019-09-25-mtc-19-0946": "graph/decision/dec-2019-09-25-mtc-19-0946-de43a118.json",
 "dec-2023-03-14-napa-23-0125": "graph/matter/03/matter-2023-03-14-23-0125-69f52ed1-03129307.json",
 "doc:62e3a64508440ef9d3cd4e1144cfba705e6c1fe054a89e8916785233b1623b11": "graph/document/de/doc-62e3a64508440ef9d3cd4e1144cfba705e6c1fe054a89e8916785233-de63aa1c.json",
 "document:nextrequest:napa-county:74005132": "graph/document/de/document-nextrequest-napa-county-74005132-de24fa92.json",
 "document:sha256:046fac67c4f1db88dd6dbb42177b4515b12de6841d1c5c369a57389486718d37": "graph/document/de/document-sha256-046fac67c4f1db88dd6dbb42177b4515b12de6841d1c-deff3b7a.json",
 "document:sha256:316c9002ddab78781973cdeba8c4f98ec1b7a912a593fcc149ee1f4c9ed07df7": "graph/document/de/document-sha256-316c9002ddab78781973cdeba8c4f98ec1b7a912a593-de6335a7.json",
 "document:sha256:38a779d3756c5ab55adc1ab2cf31e59e008cc68c651cdb414b61564bd5780407": "graph/document/de/document-sha256-38a779d3756c5ab55adc1ab2cf31e59e008cc68c651c-de7b3458.json",
 "document:sha256:3ed292d657e4017dc4a5cd2bc2627e1f91a5bdbf4aeaa08fd3be5f16ad271116": "graph/document/de/document-sha256-3ed292d657e4017dc4a5cd2bc2627e1f91a5bdbf4aea-dede02ac.json",
 "document:sha256:49989d02031ffdf6f277d6fd6b4f84597
… (146371 more characters; the full reply is in the file linked in this row)
```

<a id="call-4"></a>
### 4. Read one object with all its links (step 2 of 2)

**Returns:** JSON: the object record, plus "out" and "in": every linked object grouped by relation, each with its id, name and file.

**Writes:** nothing

**Contract** (as written; `{{…}}` explained above):

```json
{
 "method": "GET",
 "url": "https://raw.githubusercontent.com/massoumicyrus/pedroza-open-graph/main/graph/person/de/ent-person-pedroza-ded5664a.json",
 "headers": {},
 "body": null
}
```

**curl** (values as sent in the live run):

```bash
curl -sS -X GET https://raw.githubusercontent.com/massoumicyrus/pedroza-open-graph/main/graph/person/de/ent-person-pedroza-ded5664a.json
```

**Live reply:** HTTP 200, 337 ms, 651196 bytes, text/plain; charset=utf-8, run 2026-12-03T03:58:37+00:00. Expected 200: yes. [Full reply](contracts/replies/04.txt)

```
{
 "about_this_file": "One object of the Pedroza / Napa public graph. \"record\" is the object exactly as published. \"out\" and \"in\" are its relationships: out = this object -> other, in = other -> this. Each relation lists at most 200 neighbours; \"count\" is the true total (all are in data/edges*.jsonl). \"path\" is the neighbour's file in this repository. Start of the graph: graph/README.md.",
 "id": "ENT-PERSON-PEDROZA",
 "type": "person",
 "name": "Alfredo Pedroza",
 "md": "graph/person/de/ent-person-pedroza-ded5664a.md",
 "json": "graph/person/de/ent-person-pedroza-ded5664a.json",
 "url": "https://raw.githubusercontent.com/massoumicyrus/pedroza-open-graph/main/graph/person/de/ent-person-pedroza-ded5664a.json",
 "aliases": [
  "Alfredo Pedroza",
  "donor:alfredo-pedroza",
  "donor:pedroza-alfredo",
  "person-alfredo-pedroza",
  "person:alfredo-pedroza",
  "person:alfredo-pedroza ('business properties')",
  "person:alfredo-pedroza (Public Comment Ep. 36)",
  "person:pedroza",
  "person:pedroza-alfredo"
 ],
 "record": {
  "canonical_name": "Alfredo Pedroza",
  "history": [
   {
    "action": "edit",
    "at": "2026-11-16T11:47:33.055Z",
    "previous_hash": "f463548b18f0de858a0f3829bd9e4f2521cd1662026b3ef5f890aa5c02554cf3",
    "reason": "Reconcile original public source evidence and reciprocal graph traversal"
   }
  ],
  "id": "ENT-PERSON-PEDROZA",
  "name": "Alfredo Pedroza",
  "provenance": [
   {
    "locator": "records/ENT-PERSON-PEDROZA",
    "source_id": "source:build:jarticle:pedroza-protocol:v9"
   },
   {
    "locator": "records/ENT-PERSON-PEDROZA",
    "source_id": "source:gmail:attachment:1a1ca729722a9946"
   },
   {
    "locator": "records/ENT-PERSON-PEDROZA",
    "source_id": "source:build:public:pedroza-protocol:v3"
   },
   {
    "locator": "records/ENT-PERSON-PEDROZA",
    "source_id": "source:archive:2026-11-12"
   }
  ],
  "query_terms": [
   {
    "kind": "verified_surname",
    "value": "Pedroza"
   },
   {
    "kind": "request_spelling",
    "value": "Pedroxa",
    "verified_alias": false
   }
  ],
  "source_ids": [
   "page:https://www.napacounty.gov/m/newsflash/home/detail/641",
   "doc:d0bfb617235671c0b7bc22d24252f13de011c43943c87ccec4db6668e4636747"
  ],
  "source_versions": {
   "archive-v8": "sha256:a699ed3c0f0b1600e825ca308f6dd7563b29f592acf326b3ca6ea89c30aa47fc",
   "build-v9": "sha256:a699ed3c0f0b1600e825ca308f6dd7563b29f592acf326b3ca6ea89c30aa47fc",
   "person-export-2026-11-11.1": "sha256:a699ed3c0f0b1600e825ca308f6d
… (648513 more characters; the full reply is in the file linked in this row)
```

<a id="call-5"></a>
### 5. List every published version

**Returns:** JSON array of releases; each lists downloadable files (pedroza-graph.json.gz = everything in one file, pedroza.sqlite.gz = a database).

**Writes:** nothing

**Contract** (as written; `{{…}}` explained above):

```json
{
 "method": "GET",
 "url": "https://api.github.com/repos/massoumicyrus/pedroza-open-graph/releases",
 "headers": {},
 "body": null
}
```

**curl** (values as sent in the live run):

```bash
curl -sS -X GET https://api.github.com/repos/massoumicyrus/pedroza-open-graph/releases
```

**Live reply:** HTTP 200, 392 ms, 10658 bytes, application/json; charset=utf-8, run 2026-12-03T03:58:38+00:00. Expected 200: yes. [Full reply](contracts/replies/05.txt)

```
[
 {
  "url": "https://api.github.com/repos/massoumicyrus/pedroza-open-graph/releases/467171478",
  "assets_url": "https://api.github.com/repos/massoumicyrus/pedroza-open-graph/releases/467171478/assets",
  "upload_url": "https://uploads.github.com/repos/massoumicyrus/pedroza-open-graph/releases/467171478/assets{?name,label}",
  "html_url": "https://github.com/massoumicyrus/pedroza-open-graph/releases/tag/v3860.1",
  "id": 467171478,
  "author": {
   "login": "massoumicyrus",
   "id": 45312202,
   "node_id": "MDQ6VXNlcjQ1MzEyMjAy",
   "avatar_url": "https://avatars.githubusercontent.com/u/45312202?v=4",
   "gravatar_id": "",
   "url": "https://api.github.com/users/massoumicyrus",
   "html_url": "https://github.com/massoumicyrus",
   "followers_url": "https://api.github.com/users/massoumicyrus/followers",
   "following_url": "https://api.github.com/users/massoumicyrus/following{/other_user}",
   "gists_url": "https://api.github.com/users/massoumicyrus/gists{/gist_id}",
   "starred_url": "https://api.github.com/users/massoumicyrus/starred{/owner}{/repo}",
   "subscriptions_url": "https://api.github.com/users/massoumicyrus/subscriptions",
   "organizations_url": "https://api.github.com/users/massoumicyrus/orgs",
   "repos_url": "https://api.github.com/users/massoumicyrus/repos",
   "events_url": "https://api.github.com/users/massoumicyrus/events{/privacy}",
   "received_events_url": "https://api.github.com/users/massoumicyrus/received_events",
   "type": "User",
   "user_view_type": "public",
   "site_admin": false
  },
  "node_id": "RE_kwDOWE4VTM4b2HiW",
  "tag_name": "v3860.1",
  "target_commitish": "main",
  "name": "Live revision 3860 — single JSON + SQLite",
  "draft": false,
  "immutable": false,
  "prerelease": false,
  "created_at": "2026-12-03T02:23:18Z",
  "updated_at": "2026-12-03T02:37:44Z",
  "published_at": "2026-12-03T02:37:44Z",
  "assets": [
   {
    "url": "https://api.github.com/repos/massoumicyrus/pedroza-open-graph/releases/assets/825139037",
    "id": 825139037,
    "node_id": "RA_kwDOWE4VTM4xLp9d",
    "name": "pedroza-graph.json.gz",
    "label": "",
    "uploader": {
     "login": "massoumicyrus",
     "id": 45312202,
     "node_id": "MDQ6VXNlcjQ1MzEyMjAy",
     "avatar_url": "https://avatars.githubusercontent.com/u/45312202?v=4",
     "gravatar_id": "",
     "url": "https://api.github.com/users/massoumicyrus",
     "html_url": "https://github.com/massoumicyrus",
     "followers_url": "https://api.github.com/users/massoumicyrus/follow
… (7466 more characters; the full reply is in the file linked in this row)
```

## Level 2

Read one thing from the live site by its address. No key.

<a id="call-6"></a>
### 6. The live self-describing contract

**Returns:** JSON describing the whole live graph: counts, every operation (method, path, body), vocabulary, evidence rules, examples. A cold reader starts here.

**Writes:** nothing

**Contract** (as written; `{{…}}` explained above):

```json
{
 "method": "GET",
 "url": "https://miscsubjects.com/graph/pedroza.json",
 "headers": {},
 "body": null
}
```

**curl** (values as sent in the live run):

```bash
curl -sS -X GET https://miscsubjects.com/graph/pedroza.json
```

**Live reply:** HTTP 200, 18004 ms, 112522 bytes, application/json;charset=utf-8, run 2026-12-03T03:58:38+00:00. Expected 200: yes. [Full reply](contracts/replies/06.txt)

```
{
 "id": "pedroza-graph",
 "schema": "pedroza-graph-contract/1",
 "origin": "https://api.miscsubjects.com",
 "system_documentation": "https://github.com/massoumicyrus/object-graph-public/blob/main/docs/AI_SYSTEM_IDENTITY_AND_CAPABILITIES.md",
 "build_execution_contract": "https://miscsubjects.com/graph/execution-contract.json",
 "subject_id": "ENT-PERSON-PEDROZA",
 "storage": "Existing Google Firestore objects collection and content-addressed Cloud Storage blobs",
 "identity": "One addressable node per canonical ID. A nested representation and an incoming relationship refer to that same ID. Source observations, source values, documents, entities and identity candidates remain distinct. Names alone do not merge identities.",
 "source": "https://miscsubjects.com/exports/pedroza-canonical.json",
 "revision": "2f6ed0c247e86b38de965ab61a751cf8dd88647a6b6416d84579fda864e0beb0",
 "counts": {
  "objects": 857137,
  "relationships": 1537667,
  "source_records": 1423,
  "source_relationships": 1369,
  "source_observations": 547521,
  "unique_source_values": 205083,
  "source_objects": 14565,
  "content_objects": 1423,
  "retained_content_references": 2494,
  "original_manifest_id": "sha256:4db333577d6cf57dc5efc64e65e0ec21c2cdb29ffc9bc1f00e0786f5d875cd69",
  "entity_registry_rows": 1007,
  "types": {
   "graph": 2,
   "web_page": 132,
   "document": 2848,
   "person": 1769,
   "business": 221,
   "organization": 1273,
   "fact": 60302,
   "public_office": 5,
   "public_records_request": 148,
   "agency_closure_notice": 10,
   "agency_release_notice": 7,
   "outbound_message": 44,
   "thread_reply_or_forward": 4,
   "agency_submission_receipt": 76,
   "agency_request_update": 5,
   "agency_acknowledgment_with_tracking_number": 1,
   "correspondence": 358,
   "agency_generic_auto_acknowledgment": 3,
   "native_task": 21,
   "protocol_task": 305,
   "sheet_reported_task": 288,
   "task_receipt": 1,
   "proposed_evidence_acquisition": 183,
   "historical_author_note": 1,
   "google_workbook": 41,
   "sheet_tab": 110,
   "canonical_article_revision": 1,
   "public_article_snapshot": 1,
   "private_historical_handoff": 1,
   "historical_person_export_attachment": 1,
   "working_protocol_specification": 1,
   "native_task_api": 1,
   "native_task_receipt": 1,
   "request_text_packet": 1,
   "historical_private_note": 1,
   "gmail_message": 155,
   "released_agency_document": 71,
   "source_link_cited_by_workbook": 14181,
   "official_custodian": 20,
   "agency_production": 
… (152279 more characters; the full reply is in the file linked in this row)
```

<a id="call-7"></a>
### 7. One object by id

**Returns:** JSON: the object, its neighbours (one step), its hash, and links to its page and canvas.

**Writes:** nothing

**Contract** (as written; `{{…}}` explained above):

```json
{
 "method": "GET",
 "url": "https://miscsubjects.com/graph/object.json?id=ENT-PERSON-PEDROZA",
 "headers": {},
 "body": null
}
```

**curl** (values as sent in the live run):

```bash
curl -sS -X GET 'https://miscsubjects.com/graph/object.json?id=ENT-PERSON-PEDROZA'
```

**Live reply:** HTTP 200, 797 ms, 350853 bytes, application/json;charset=utf-8, run 2026-12-03T03:58:56+00:00. Expected 200: yes. [Full reply](contracts/replies/07.txt)

```
{
 "graph": "pedroza",
 "public_revision": "3e6519f7ef85c8e978b19750252914649e4f7fdab7de004cb7556c8d2a2242e6",
 "root": "ENT-PERSON-PEDROZA",
 "object": {
  "id": "ENT-PERSON-PEDROZA",
  "type": "person",
  "name": "Alfredo Pedroza",
  "source_ids": [
   "page:https://www.napacounty.gov/m/newsflash/home/detail/641",
   "doc:d0bfb617235671c0b7bc22d24252f13de011c43943c87ccec4db6668e4636747"
  ],
  "provenance": [
   {
    "locator": "records/ENT-PERSON-PEDROZA",
    "source_id": "source:build:jarticle:pedroza-protocol:v9"
   },
   {
    "locator": "records/ENT-PERSON-PEDROZA",
    "source_id": "source:gmail:attachment:1a1ca729722a9946"
   },
   {
    "locator": "records/ENT-PERSON-PEDROZA",
    "source_id": "source:build:public:pedroza-protocol:v3"
   },
   {
    "locator": "records/ENT-PERSON-PEDROZA",
    "source_id": "source:archive:2026-11-12"
   }
  ],
  "source_versions": {
   "archive-v8": "sha256:a699ed3c0f0b1600e825ca308f6dd7563b29f592acf326b3ca6ea89c30aa47fc",
   "build-v9": "sha256:a699ed3c0f0b1600e825ca308f6dd7563b29f592acf326b3ca6ea89c30aa47fc",
   "person-export-2026-11-11.1": "sha256:a699ed3c0f0b1600e825ca308f6dd7563b29f592acf326b3ca6ea89c30aa47fc",
   "public-v3": "sha256:a699ed3c0f0b1600e825ca308f6dd7563b29f592acf326b3ca6ea89c30aa47fc"
  },
  "canonical_name": "Alfredo Pedroza",
  "query_terms": [
   {
    "kind": "verified_surname",
    "value": "Pedroza"
   },
   {
    "kind": "request_spelling",
    "value": "Pedroxa",
    "verified_alias": false
   }
  ],
  "visibility": "public",
  "history": [
   {
    "action": "edit",
    "at": "2026-11-16T11:47:33.055Z",
    "previous_hash": "f463548b18f0de858a0f3829bd9e4f2521cd1662026b3ef5f890aa5c02554cf3",
    "reason": "Reconcile original public source evidence and reciprocal graph traversal"
   }
  ],
  "graph_contract": "https://api.miscsubjects.com/graph/pedroza.json",
  "canonical_aliases": [
   {
    "id": "person-alfredo-pedroza",
    "identity_evidence": {
     "source": "https://www.napacounty.gov/m/newsflash/home/detail/641",
     "match": "Both source records identify the former Napa County District 4 supervisor; namesakes remain distinct.",
     "observed_at": "2026-11-15T00:41:59.570Z"
    },
    "provenance": [
     {
      "source_id": "sheetrow:1wbGCjmFlATq23Mp0-6_kTQt1bzqlgGGqwt2juOYRvl0:0:17438",
      "locator": "canonical_name and entity_type"
     }
    ]
   },
   {
    "id": "donor:alfredo-pedroza",
    "identity_evidence": {
     "alias_id": "donor:alfredo-pedroza",
     "ca
… (439349 more characters; the full reply is in the file linked in this row)
```

<a id="call-8"></a>
### 8. The whole contract as plain text

**Returns:** Plain text: the complete execution contract, readable without any JSON tool. Other views: all, facts, requests, reconciliation.

**Writes:** nothing

**Contract** (as written; `{{…}}` explained above):

```json
{
 "method": "GET",
 "url": "https://miscsubjects.com/graph/pedroza.txt?view=contract",
 "headers": {},
 "body": null
}
```

**curl** (values as sent in the live run):

```bash
curl -sS -X GET 'https://miscsubjects.com/graph/pedroza.txt?view=contract'
```

**Live reply:** HTTP 200, 2095 ms, 602006 bytes, text/plain; charset=utf-8, run 2026-12-03T03:58:57+00:00. Expected 200: yes. [Full reply](contracts/replies/08.txt)

```
PEDROZA OBJECT GRAPH — COMPLETE PLAIN-TEXT CONTRACT VIEW
Dataset revision: 2f6ed0c247e86b38de965ab61a751cf8dd88647a6b6416d84579fda864e0beb0
Live revision: 4101
Visibility: public view
This is a complete field-by-field representation of this view, not a prose summary. Original source wording, qualifications and retained binary-container strings are preserved. Historical source assertions are not newly verified findings. Current canonical objects appear once; aliases remain references. Private objects and retained tombstones are excluded from the public view.

EXECUTION CONTRACT
id: pedroza-graph
schema: pedroza-graph-contract/1
origin: https://api.miscsubjects.com
system_documentation: https://github.com/massoumicyrus/object-graph-public/blob/main/docs/AI_SYSTEM_IDENTITY_AND_CAPABILITIES.md
build_execution_contract: https://miscsubjects.com/graph/execution-contract.json
subject_id: ENT-PERSON-PEDROZA
storage: Existing Google Firestore objects collection and content-addressed Cloud Storage blobs
identity: One addressable node per canonical ID. A nested representation and an incoming relationship refer to that same ID. Source observations, source values, documents, entities and identity candidates remain distinct. Names alone do not merge identities.
source: https://miscsubjects.com/exports/pedroza-canonical.json
revision: 2f6ed0c247e86b38de965ab61a751cf8dd88647a6b6416d84579fda864e0beb0
counts.objects: 857137
counts.relationships: 1537667
counts.source_records: 1423
counts.source_relationships: 1369
counts.source_observations: 547521
counts.unique_source_values: 205083
counts.source_objects: 14565
counts.content_objects: 1423
counts.retained_content_references: 2494
counts.original_manifest_id: sha256:4db333577d6cf57dc5efc64e65e0ec21c2cdb29ffc9bc1f00e0786f5d875cd69
counts.entity_registry_rows: 1007
counts.types.graph: 2
counts.types.web_page: 132
counts.types.document: 2848
counts.types.person: 1769
counts.types.business: 221
counts.types.organization: 1273
counts.types.fact: 60302
counts.types.public_office: 5
counts.types.public_records_request: 148
counts.types.agency_closure_notice: 10
counts.types.agency_release_notice: 7
counts.types.outbound_message: 44
counts.types.thread_reply_or_forward: 4
counts.types.agency_submission_receipt: 76
counts.types.agency_request_update: 5
counts.types.agency_acknowledgment_with_tracking_number: 1
counts.types.correspondence: 358
counts.types.agency_generic_auto_acknowledgment: 3
counts.types.native_task: 21
counts.type
… (599431 more characters; the full reply is in the file linked in this row)
```

<a id="call-9"></a>
### 9. A published article as JSON

**Returns:** JSON: the whole article object (title, facts, body, sources with quotes and hashes).

**Writes:** nothing

**Contract** (as written; `{{…}}` explained above):

```json
{
 "method": "GET",
 "url": "https://miscsubjects.com/a/pedroza-protocol.json",
 "headers": {},
 "body": null
}
```

**curl** (values as sent in the live run):

```bash
curl -sS -X GET https://miscsubjects.com/a/pedroza-protocol.json
```

**Live reply:** HTTP 200, 598 ms, 324679 bytes, application/json, run 2026-12-03T03:58:59+00:00. Expected 200: yes. [Full reply](contracts/replies/09.txt)

```
{
 "schema": "https://miscsubjects.com/schemas/jarticle.json",
 "status": "published",
 "slug": "pedroza-protocol",
 "title": "Pedroza Protocol",
 "type": "article",
 "kind": "procedure",
 "visibility": "public",
 "listed": false,
 "summary": "A portable public-records graph of Alfredo Pedroza’s official decisions, documented commercial records, and the work to verify outstanding questions.",
 "body": "## Public records graph\n\nThe JSON contains the records, their sources, their relationships, the task history and the submission contract. A copy can be queried locally.\n\n[Open the complete protocol JSON](https://miscsubjects.com/a/pedroza-protocol.json)\n\n## Task register\n\nThe register shows source-reported and native task states. Recorded timestamps are included with each task in the JSON.\n\n[[widget:task-register]]\n\n## Working with the graph\n\nStart with the public JSON and the completion criteria for a claimable task. The workflow in the JSON defines credentialed claims, evidence submission, task archiving and publication updates.",
 "facts": {
  "protocol": {
   "name": "Pedroza Protocol",
   "as_of": "2026-11-11T07:18:28.000Z",
   "timezone": "America/Los_Angeles",
   "purpose": "A portable public-records graph for Alfredo Pedroza's official decisions and documented material commercial relationships in Napa. The snapshot includes its own records, edges, task history, completion schema and query instructions.",
   "authority": "Public agency decisions, institutional records, recorded commercial instruments, disclosed financial interests and relevant public professional roles.",
   "limits": {
    "snapshot": "Each export is complete for the published version. Its as_of and the envelope version identify the observation time. Live changes appear after a verified publication update.",
    "public_evidence": "Public records and source registry references. Document bytes stay with their public custodians. Facts are accompanied by source records, locators and dates in this export.",
    "source_status": "A source-queue completion is a recorded source report. Native completion is a separate event with build evidence. The public graph includes verified material findings and scoped open questions.",
    "exclusions": [
     "private task receipts and workbook links",
     "private contacts and residential locations",
     "unverified identity joins or allegations as facts",
     "water and hydrology",
     "unrelated private matters"
    ],
    "time_u
… (411568 more characters; the full reply is in the file linked in this row)
```

<a id="call-10"></a>
### 10. Schema of an article

**Returns:** JSON Schema: every field an article may have.

**Writes:** nothing

**Contract** (as written; `{{…}}` explained above):

```json
{
 "method": "GET",
 "url": "https://miscsubjects.com/schemas/jarticle.json",
 "headers": {},
 "body": null
}
```

**curl** (values as sent in the live run):

```bash
curl -sS -X GET https://miscsubjects.com/schemas/jarticle.json
```

**Live reply:** HTTP 200, 216 ms, 10494 bytes, application/schema+json; charset=utf-8, run 2026-12-03T03:59:00+00:00. Expected 200: yes. [Full reply](contracts/replies/10.txt)

```
{
 "$schema": "https://json-schema.org/draft/2020-12/schema",
 "$id": "https://miscsubjects.com/schemas/jarticle.json",
 "title": "jarticle/1: an article as one JSON object",
 "type": "object",
 "required": [
  "slug",
  "title"
 ],
 "additionalProperties": true,
 "properties": {
  "schema": {
   "const": "jarticle/1"
  },
  "type": {
   "const": "article",
   "description": "what this build holds it as: every article is type = article"
  },
  "slug": {
   "type": "string",
   "pattern": "^[a-z0-9][a-z0-9-]{0,199}$",
   "description": "the address: /a/<slug>"
  },
  "title": {
   "type": "string",
   "maxLength": 300
  },
  "kind": {
   "type": "string",
   "description": "what the article is about: person, house, company, model, procedure, concept, place, event, product … any word"
  },
  "listed": {
   "type": "boolean",
   "default": true,
   "description": "false keeps a published object accessible by URL but omits it from automatic public discovery; it is not private"
  },
  "visibility": {
   "enum": [
    "public",
    "private"
   ],
   "description": "Private objects and files require the terminal key. Omitted retains existing behavior."
  },
  "status": {
   "enum": [
    "draft",
    "published"
   ],
   "default": "draft",
   "description": "a draft opens only for the owner"
  },
  "summary": {
   "type": "string",
   "description": "one or two sentences; the lead under the title and the card text when another article carries this one"
  },
  "hero": {
   "type": "string",
   "description": "an image address"
  },
  "byline": {
   "type": "string"
  },
  "model": {
   "type": "string",
   "description": "the model that wrote it, an OpenRouter id like anthropic/claude-opus-4"
  },
  "tags": {
   "type": "array",
   "items": {
    "type": "string"
   }
  },
  "facts": {
   "type": "object",
   "description": "the article’s data, nested as deep as needed. A card of this article shows card_fields from here; ![[slug#facts.a.b]] shows one piece"
  },
  "card_fields": {
   "type": "array",
   "items": {
    "type": "string"
   },
   "description": "paths under facts a card of this article shows (at most 6); without it the first 4 plain facts"
  },
  "ontology": {
   "type": "object",
   "properties": {
    "above": {
     "type": "array",
     "items": {
      "type": "string"
     }
    },
    "below": {
     "type": "array",
     "items": {
      "type": "string"
     }
    },
    "adjacent": {
     "type": "array",
     "items": {
      "type": "st
… (7058 more characters; the full reply is in the file linked in this row)
```

## Level 3

Search: send a question as JSON, get matching objects. No key.

<a id="call-11"></a>
### 11. Search by words

**Returns:** JSON {total, returned, items, next}: objects whose text matches, best first.

**Writes:** nothing

**Contract** (as written; `{{…}}` explained above):

```json
{
 "method": "GET",
 "url": "https://miscsubjects.com/graph/query.json?q=%7B%22graph%22%3A%22pedroza%22%2C%22q%22%3A%22Walt%20Ranch%22%2C%22limit%22%3A5%7D",
 "headers": {},
 "body": null
}
```

**curl** (values as sent in the live run):

```bash
curl -sS -X GET 'https://miscsubjects.com/graph/query.json?q=%7B%22graph%22%3A%22pedroza%22%2C%22q%22%3A%22Walt%20Ranch%22%2C%22limit%22%3A5%7D'
```

**Live reply:** HTTP 200, 83960 ms, 45797 bytes, application/json;charset=utf-8, run 2026-12-03T03:59:00+00:00. Expected 200: yes. [Full reply](contracts/replies/11.txt)

```
{
 "graph": "pedroza",
 "query": {
  "graph": "pedroza",
  "q": "Walt Ranch",
  "limit": 5
 },
 "total": 4373,
 "returned": 5,
 "items": [
  {
   "id": "acquisition:G031",
   "type": "proposed_evidence_acquisition",
   "work_id": "G031",
   "title": "Preapplication and appeal communications",
   "custodian": "County PBES",
   "domain": "Land scarcity",
   "priority_as_reported": "P2",
   "source_state": "Named Walt Ranch scope already filed; other cases require IDs",
   "proposal_ref": "sha256:fbd485479621ef9a12031c00c8bc962e77ade80d0496f95c33dfd26901096339",
   "success_not_inferred": true,
   "provenance": [
    {
     "source_id": "source:build:checked-in-head:2026-11-13.1",
     "locator": "acquisitions/G031"
    }
   ],
   "name": "Preapplication and appeal communications",
   "visibility": "public",
   "graph_contract": "https://api.miscsubjects.com/graph/pedroza.json",
   "canonical_aliases": [],
   "hash": "6fbed7cc88bebf97054e29671cd29a1c0a60eb6b59427d2840de457f3d2d4d00",
   "json": "https://api.miscsubjects.com/graph/object.json?id=acquisition%3AG031",
   "page": "https://miscsubjects.com/graph/record?id=acquisition%3AG031"
  },
  {
   "id": "acquisition:G074",
   "type": "proposed_evidence_acquisition",
   "work_id": "G074",
   "title": "Walt Ranch applicant/agent/owner chain",
   "custodian": "County PBES",
   "domain": "High-value tracks",
   "priority_as_reported": "P1",
   "source_state": "Sent by email — agency IDs pending | Existing appeal and mitigation scope; new acquisition and financing filed separately",
   "proposal_ref": "sha256:e8a57d0d452ff2347a7c39106bc49d733a6a875b87ffbca6d82785e3acb03990",
   "success_not_inferred": true,
   "provenance": [
    {
     "source_id": "source:build:checked-in-head:2026-11-13.1",
     "locator": "acquisitions/G074"
    }
   ],
   "name": "Walt Ranch applicant/agent/owner chain",
   "visibility": "public",
   "graph_contract": "https://api.miscsubjects.com/graph/pedroza.json",
   "canonical_aliases": [],
   "hash": "435d71e8fd5f74f6ec28636fee13490bee6ed152df4e4ac7588042a9e3d4cca4",
   "json": "https://api.miscsubjects.com/graph/object.json?id=acquisition%3AG074",
   "page": "https://miscsubjects.com/graph/record?id=acquisition%3AG074"
  },
  {
   "id": "acquisition:murray:MR-039",
   "type": "proposed_evidence_acquisition",
   "title": "MR-039 — Public roles",
   "request_plan_id": "MR-039",
   "domain": "Public roles",
   "priority": "P1",
   "custodian": "Napa County AAB administrator",
   "route":
… (75875 more characters; the full reply is in the file linked in this row)
```

<a id="call-12"></a>
### 12. Every object of one type

**Returns:** JSON {results, next}: all 9 hypothesis objects with their statements (in items).

**Writes:** nothing

**Contract** (as written; `{{…}}` explained above):

```json
{
 "method": "POST",
 "url": "https://miscsubjects.com/api/jarticles/query",
 "headers": {
  "content-type": "application/json"
 },
 "body": {
  "graph": "pedroza",
  "type": "hypothesis",
  "limit": 20
 }
}
```

**curl** (values as sent in the live run):

```bash
curl -sS -X POST -H 'content-type: application/json' --data-binary '{"graph": "pedroza", "type": "hypothesis", "limit": 20}' https://miscsubjects.com/api/jarticles/query
```

**Live reply:** HTTP 200, 10006 ms, 42790 bytes, application/json;charset=utf-8, run 2026-12-03T04:00:24+00:00. Expected 200: yes. [Full reply](contracts/replies/12.txt)

```
{
 "graph": "pedroza",
 "query": {
  "graph": "pedroza",
  "type": "hypothesis",
  "limit": 20
 },
 "total": 9,
 "returned": 9,
 "items": [
  {
   "id": "hypothesis:airport-lease-conflict",
   "kind": "hypothesis",
   "name": "Airport FBO lease path — conflict",
   "degree": 1,
   "props": {
    "statement": "The FBO process was undermined from inside: the Grand Jury found a lack of common vision, alleged misuse of closed sessions, and leaks; a federal subpoena then sought the Grand Jury's own investigative material from County Counsel.",
    "source": "AT-07"
   },
   "type": "hypothesis",
   "visibility": "public",
   "provenance": [
    {
     "source_id": "document:napa-working-graph:2026-11-18:bf4d4b449b7a2f09",
     "locator": "objects.jsonl:12567",
     "source_sha256": "3f7ad1835fd44f3c944f251e91162e851fa257011092aa29f42c0cc140af2f3e"
    }
   ],
   "graph_contract": "https://api.miscsubjects.com/graph/pedroza.json",
   "canonical_aliases": [],
   "hash": "9ab916550cd036094b41b2c2e53d7ff53479aa31909a7feca249e6403a8ca0df",
   "json": "https://api.miscsubjects.com/graph/object.json?id=hypothesis%3Aairport-lease-conflict",
   "page": "https://miscsubjects.com/graph/record?id=hypothesis%3Aairport-lease-conflict"
  },
  {
   "id": "hypothesis:airport-lease-disclosed-interest",
   "kind": "hypothesis",
   "name": "Airport FBO lease path — disclosed-interest",
   "degree": 1,
   "props": {
    "statement": "The process record is public end to end: grand jury report (2022-06-21), county Sec. 933 response, executed leases and guaranties retrieved from Legistar.",
    "source": "AT-07"
   },
   "type": "hypothesis",
   "visibility": "public",
   "provenance": [
    {
     "source_id": "document:napa-working-graph:2026-11-18:bf4d4b449b7a2f09",
     "locator": "objects.jsonl:12566",
     "source_sha256": "3f7ad1835fd44f3c944f251e91162e851fa257011092aa29f42c0cc140af2f3e"
    }
   ],
   "graph_contract": "https://api.miscsubjects.com/graph/pedroza.json",
   "canonical_aliases": [],
   "hash": "7b3f7aaac5655816b15db0e483c93428f2ccd4bea47d0ee0000d9866ec6d5db6",
   "json": "https://api.miscsubjects.com/graph/object.json?id=hypothesis%3Aairport-lease-disclosed-interest",
   "page": "https://miscsubjects.com/graph/record?id=hypothesis%3Aairport-lease-disclosed-interest"
  },
  {
   "id": "hypothesis:airport-lease-ordinary-course",
   "kind": "hypothesis",
   "name": "Airport FBO lease path — ordinary-course",
   "degree": 1,
   "props": {
    "statement": "A decade-l
… (72524 more characters; the full reply is in the file linked in this row)
```

<a id="call-13"></a>
### 13. Filter on a field

**Returns:** JSON: public-records requests whose latest state mentions clarification.

**Writes:** nothing

**Contract** (as written; `{{…}}` explained above):

```json
{
 "method": "POST",
 "url": "https://miscsubjects.com/api/jarticles/query",
 "headers": {
  "content-type": "application/json"
 },
 "body": {
  "graph": "pedroza",
  "type": "public_records_request",
  "where": {
   "latest_observed_state": {
    "contains": "clarification"
   }
  },
  "limit": 20
 }
}
```

**curl** (values as sent in the live run):

```bash
curl -sS -X POST -H 'content-type: application/json' --data-binary '{"graph": "pedroza", "type": "public_records_request", "where": {"latest_observed_state": {"contains": "clarification"}}, "limit": 20}' https://miscsubjects.com/api/jarticles/query
```

**Live reply:** HTTP 200, 8222 ms, 76707 bytes, application/json;charset=utf-8, run 2026-12-03T04:00:34+00:00. Expected 200: yes. [Full reply](contracts/replies/13.txt)

```
{
 "graph": "pedroza",
 "query": {
  "graph": "pedroza",
  "type": "public_records_request",
  "where": {
   "latest_observed_state": {
    "contains": "clarification"
   }
  },
  "limit": 20
 },
 "total": 6,
 "returned": 6,
 "items": [
  {
   "id": "request:caltrans-district-4:PX-21",
   "type": "public_records_request",
   "agency_id": "organization:records-custodian:caltrans-district-4",
   "agency_label": "Caltrans District 4",
   "tracking_id": "PX-21",
   "aliases": [],
   "title": "State-held NVTA and Napa transportation project files",
   "portal_url": null,
   "workbook_entries": [
    {
     "source_row": "sheetrow:1nodXUL3ubvOnCgBwTNlZC2KijmVc6uW70Bpi6iN0Oqw:2035809293:85",
     "reported_status": "Sent by email — agency ID pending",
     "reported_filed_at_pt": "2026-11-13 07:34:14",
     "most_recent_response_in_sheet_pt": null,
     "agency_response_summary": "Gmail Sent evidence verified. Agency case number pending.",
     "submission_evidence": "https://mail.google.com/mail/u/?authuser=[requester email]#sent/1a1d58b8a77aad1b",
     "response_evidence": null,
     "subject_connection": "New or residual record series"
    }
   ],
   "original_text": [
    {
     "source_id": "source:drive:1gbf_4Ia_pK7upqOSZougAUQT9mhamH_d",
     "packet_entry": 92,
     "scope_label": "Available request text",
     "content_ref": "sha256:2cd8c38b5890c6c9e45c99ea1c656a58649a50b6a2e55955c1f1374c09878982",
     "verification": "request wording present in supplied packet; filing verified separately"
    },
    {
     "source_id": "source:mail:0:1a1d58b8a77aad1b",
     "content_ref": "sha256:2cd8c38b5890c6c9e45c99ea1c656a58649a50b6a2e55955c1f1374c09878982",
     "verification": "sent mailbox records the actual outgoing message"
    }
   ],
   "scope_summaries": [
    {
     "source_id": "source:sheet:1nodXUL3ubvOnCgBwTNlZC2KijmVc6uW70Bpi6iN0Oqw:2035809293",
     "locator": "row 85",
     "representation": "workbook field contains original text or a scope summary; prefer labeled packet and sent items",
     "content_ref": "sha256:2cd8c38b5890c6c9e45c99ea1c656a58649a50b6a2e55955c1f1374c09878982"
    }
   ],
   "events": [
    {
     "type": "outbound_message",
     "at": "2026-11-13T15:34:14.000Z",
     "correspondence_id": "mail:0:1a1d58b8a77aad1b",
     "source_id": "source:mail:0:1a1d58b8a77aad1b"
    },
    {
     "type": "agency_request_update",
     "at": "2026-11-13T21:23:43.000Z",
     "correspondence_id": "correspondence:gmail:1a1d6cd647eb6762",
     "source
… (108617 more characters; the full reply is in the file linked in this row)
```

<a id="call-14"></a>
### 14. Objects linked by one relation

**Returns:** JSON: every object Pedroza links to with relation voted_aye_on (his recorded aye votes).

**Writes:** nothing

**Contract** (as written; `{{…}}` explained above):

```json
{
 "method": "POST",
 "url": "https://miscsubjects.com/api/jarticles/query",
 "headers": {
  "content-type": "application/json"
 },
 "body": {
  "graph": "pedroza",
  "related": {
   "predicate": "voted_aye_on",
   "from": "ENT-PERSON-PEDROZA"
  },
  "limit": 5
 }
}
```

**curl** (values as sent in the live run):

```bash
curl -sS -X POST -H 'content-type: application/json' --data-binary '{"graph": "pedroza", "related": {"predicate": "voted_aye_on", "from": "ENT-PERSON-PEDROZA"}, "limit": 5}' https://miscsubjects.com/api/jarticles/query
```

**Live reply:** HTTP 200, 1362 ms, 46588 bytes, application/json;charset=utf-8, run 2026-12-03T04:00:42+00:00. Expected 200: yes. [Full reply](contracts/replies/14.txt)

```
{
 "graph": "pedroza",
 "query": {
  "graph": "pedroza",
  "related": {
   "predicate": "voted_aye_on",
   "from": "ENT-PERSON-PEDROZA"
  },
  "limit": 5
 },
 "total": 508,
 "returned": 5,
 "items": [
  {
   "id": "dec-2021-06-15-monopole-mnd",
   "kind": "decision",
   "name": "2021-06-15 Monopole Project MND adopted; 30-year no-cost Right-of-Way Access and Service Agreement with ITC approved",
   "degree": 1,
   "props": {
    "lanes": [
     "d"
    ]
   },
   "type": "decision",
   "visibility": "public",
   "provenance": [
    {
     "source_id": "document:napa-working-graph:2026-11-18:bf4d4b449b7a2f09",
     "locator": "objects.jsonl:1729",
     "source_sha256": "3f7ad1835fd44f3c944f251e91162e851fa257011092aa29f42c0cc140af2f3e"
    }
   ],
   "graph_contract": "https://api.miscsubjects.com/graph/pedroza.json",
   "canonical_aliases": [],
   "hash": "1e8bab0d4c4318f65f3298fb8bc79373ee893a1198bd414a71d0ab17a1cc045c",
   "json": "https://api.miscsubjects.com/graph/object.json?id=dec-2021-06-15-monopole-mnd",
   "page": "https://miscsubjects.com/graph/record?id=dec-2021-06-15-monopole-mnd"
  },
  {
   "id": "dec-2021-08-24-monopole-rejection",
   "kind": "decision",
   "name": "2021-08-24 Board confirms ad hoc recommendation to reject original monopole proposal; fire-sensing-only direction / RFP",
   "degree": 1,
   "props": {
    "lanes": [
     "d"
    ]
   },
   "type": "decision",
   "visibility": "public",
   "provenance": [
    {
     "source_id": "document:napa-working-graph:2026-11-18:bf4d4b449b7a2f09",
     "locator": "objects.jsonl:1730",
     "source_sha256": "3f7ad1835fd44f3c944f251e91162e851fa257011092aa29f42c0cc140af2f3e"
    }
   ],
   "graph_contract": "https://api.miscsubjects.com/graph/pedroza.json",
   "canonical_aliases": [],
   "hash": "cc01d2f2a1e513dc46a27aa8fc5cc1dfa4b5e6a00a552b2bd721c97e3f7bc41e",
   "json": "https://api.miscsubjects.com/graph/object.json?id=dec-2021-08-24-monopole-rejection",
   "page": "https://miscsubjects.com/graph/record?id=dec-2021-08-24-monopole-rejection"
  },
  {
   "id": "dec-2023-06-27-calfire-renewal",
   "kind": "decision",
   "name": "2023-06-27 CAL FIRE renewal Agreement 240064B — $38,680,533 (2023-2025)",
   "degree": 1,
   "props": {
    "lanes": [
     "d"
    ]
   },
   "type": "decision",
   "visibility": "public",
   "provenance": [
    {
     "source_id": "document:napa-working-graph:2026-11-18:bf4d4b449b7a2f09",
     "locator": "objects.jsonl:1738",
     "source_sha256": "3f7ad1835fd44f3c9
… (77225 more characters; the full reply is in the file linked in this row)
```

<a id="call-15"></a>
### 15. Choose which fields come back

**Returns:** JSON: only id, name and type for each pattern object.

**Writes:** nothing

**Contract** (as written; `{{…}}` explained above):

```json
{
 "method": "POST",
 "url": "https://miscsubjects.com/api/jarticles/query",
 "headers": {
  "content-type": "application/json"
 },
 "body": {
  "graph": "pedroza",
  "type": "pattern",
  "select": [
   "id",
   "name",
   "type"
  ],
  "limit": 20
 }
}
```

**curl** (values as sent in the live run):

```bash
curl -sS -X POST -H 'content-type: application/json' --data-binary '{"graph": "pedroza", "type": "pattern", "select": ["id", "name", "type"], "limit": 20}' https://miscsubjects.com/api/jarticles/query
```

**Live reply:** HTTP 200, 4106 ms, 34483 bytes, application/json;charset=utf-8, run 2026-12-03T04:00:44+00:00. Expected 200: yes. [Full reply](contracts/replies/15.txt)

```
{
 "graph": "pedroza",
 "query": {
  "graph": "pedroza",
  "type": "pattern",
  "select": [
   "id",
   "name",
   "type"
  ],
  "limit": 20
 },
 "total": 2,
 "returned": 2,
 "items": [
  {
   "id": "pattern:4900-limit-cluster",
   "name": "$4,900 maximum-limit contribution cluster, 2021H2-2022H1",
   "type": "pattern",
   "json": "https://api.miscsubjects.com/graph/object.json?id=pattern%3A4900-limit-cluster"
  },
  {
   "id": "pattern:donor-decision-collisions",
   "name": "Donor-and-decision-role collision set (9 entities)",
   "type": "pattern",
   "json": "https://api.miscsubjects.com/graph/object.json?id=pattern%3Adonor-decision-collisions"
  }
 ],
 "next": null,
 "revision": "2f6ed0c247e86b38de965ab61a751cf8dd88647a6b6416d84579fda864e0beb0",
 "live_revision": 4102,
 "coverage": {
  "source": "https://miscsubjects.com/exports/pedroza-canonical.json",
  "scope": "Every retrieved record, source, source-row occurrence, unique row value, and embedded content object in the canonical export; source registry entities and explicit relationships retain source-reported status.",
  "unresolved": [
   {
    "id": "workspace-graph-rows",
    "type": "missing_source_bytes",
    "affected_ref": "sheetrow:19qvPIDzPqq7lLMH2yuBuLHrUeVLhztJfDqcUgxP9PlY:0:73",
    "description": "The totality inventory reports separate workspace graph and staging volumes. Those source files do not appear in the authenticated build workspace searches for napa-graph or pedroza, checked Google Cloud Storage prefixes, connected Drive name searches, or the named checkout. Their inventory rows are available. The underlying workspace datasets and any unlisted sources elsewhere cannot be declared included.",
    "checked": {
     "remote_workspace": {
      "queries": [
       "napa-graph",
       "pedroza"
      ],
      "matches": 0
     },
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
     ]
    }
   },
   {
    "id": "original-request-wording",
    "type": "not_recovered_from_available_sources",
    "description": "28 entries in the request packet are labeled scope sum
… (63210 more characters; the full reply is in the file linked in this row)
```

## Level 4

Follow links, filter, page through results, chain one answer into the next call. No key.

<a id="call-16"></a>
### 16. Walk outward from one object

**Returns:** JSON {nodes, edges, next}: everything within 2 steps of Pedroza, limited to politics and work links.

**Writes:** nothing

**Contract** (as written; `{{…}}` explained above):

```json
{
 "method": "POST",
 "url": "https://miscsubjects.com/api/graph/walk",
 "headers": {
  "content-type": "application/json"
 },
 "body": {
  "id": "ENT-PERSON-PEDROZA",
  "depth": 2,
  "include": "politician,work",
  "limit": 25
 }
}
```

**curl** (values as sent in the live run):

```bash
curl -sS -X POST -H 'content-type: application/json' --data-binary '{"id": "ENT-PERSON-PEDROZA", "depth": 2, "include": "politician,work", "limit": 25}' https://miscsubjects.com/api/graph/walk
```

**Live reply:** HTTP 200, 2121 ms, 241926 bytes, application/json;charset=utf-8, run 2026-12-03T04:00:48+00:00. Expected 200: yes. [Full reply](contracts/replies/16.txt)

```
{
 "graph": "pedroza",
 "public_revision": "64f4fc556eaa0ca8c9b9916e8b11d9f8369500378cc3fcd7561acd368d3b4d6e",
 "root": "ENT-PERSON-PEDROZA",
 "object": {
  "id": "ENT-PERSON-PEDROZA",
  "type": "person",
  "name": "Alfredo Pedroza",
  "source_ids": [
   "page:https://www.napacounty.gov/m/newsflash/home/detail/641",
   "doc:d0bfb617235671c0b7bc22d24252f13de011c43943c87ccec4db6668e4636747"
  ],
  "provenance": [
   {
    "locator": "records/ENT-PERSON-PEDROZA",
    "source_id": "source:build:jarticle:pedroza-protocol:v9"
   },
   {
    "locator": "records/ENT-PERSON-PEDROZA",
    "source_id": "source:gmail:attachment:1a1ca729722a9946"
   },
   {
    "locator": "records/ENT-PERSON-PEDROZA",
    "source_id": "source:build:public:pedroza-protocol:v3"
   },
   {
    "locator": "records/ENT-PERSON-PEDROZA",
    "source_id": "source:archive:2026-11-12"
   }
  ],
  "source_versions": {
   "archive-v8": "sha256:a699ed3c0f0b1600e825ca308f6dd7563b29f592acf326b3ca6ea89c30aa47fc",
   "build-v9": "sha256:a699ed3c0f0b1600e825ca308f6dd7563b29f592acf326b3ca6ea89c30aa47fc",
   "person-export-2026-11-11.1": "sha256:a699ed3c0f0b1600e825ca308f6dd7563b29f592acf326b3ca6ea89c30aa47fc",
   "public-v3": "sha256:a699ed3c0f0b1600e825ca308f6dd7563b29f592acf326b3ca6ea89c30aa47fc"
  },
  "canonical_name": "Alfredo Pedroza",
  "query_terms": [
   {
    "kind": "verified_surname",
    "value": "Pedroza"
   },
   {
    "kind": "request_spelling",
    "value": "Pedroxa",
    "verified_alias": false
   }
  ],
  "visibility": "public",
  "history": [
   {
    "action": "edit",
    "at": "2026-11-16T11:47:33.055Z",
    "previous_hash": "f463548b18f0de858a0f3829bd9e4f2521cd1662026b3ef5f890aa5c02554cf3",
    "reason": "Reconcile original public source evidence and reciprocal graph traversal"
   }
  ],
  "graph_contract": "https://api.miscsubjects.com/graph/pedroza.json",
  "canonical_aliases": [
   {
    "id": "person-alfredo-pedroza",
    "identity_evidence": {
     "source": "https://www.napacounty.gov/m/newsflash/home/detail/641",
     "match": "Both source records identify the former Napa County District 4 supervisor; namesakes remain distinct.",
     "observed_at": "2026-11-15T00:41:59.570Z"
    },
    "provenance": [
     {
      "source_id": "sheetrow:1wbGCjmFlATq23Mp0-6_kTQt1bzqlgGGqwt2juOYRvl0:0:17438",
      "locator": "canonical_name and entity_type"
     }
    ]
   },
   {
    "id": "donor:alfredo-pedroza",
    "identity_evidence": {
     "alias_id": "donor:alfredo-pedroza",
     "ca
… (312581 more characters; the full reply is in the file linked in this row)
```

<a id="call-17"></a>
### 17. Walk both directions, with evidence

**Returns:** JSON: one records request, its correspondence and released documents, with the source edges.

**Writes:** nothing

**Contract** (as written; `{{…}}` explained above):

```json
{
 "method": "POST",
 "url": "https://miscsubjects.com/api/graph/walk",
 "headers": {
  "content-type": "application/json"
 },
 "body": {
  "id": "request:napa-county:26-1578",
  "depth": 1,
  "direction": "both",
  "include_evidence": true,
  "limit": 25
 }
}
```

**curl** (values as sent in the live run):

```bash
curl -sS -X POST -H 'content-type: application/json' --data-binary '{"id": "request:napa-county:26-1578", "depth": 1, "direction": "both", "include_evidence": true, "limit": 25}' https://miscsubjects.com/api/graph/walk
```

**Live reply:** HTTP 200, 3276 ms, 288776 bytes, application/json;charset=utf-8, run 2026-12-03T04:00:50+00:00. Expected 200: yes. [Full reply](contracts/replies/17.txt)

```
{
 "graph": "pedroza",
 "public_revision": "64f4fc556eaa0ca8c9b9916e8b11d9f8369500378cc3fcd7561acd368d3b4d6e",
 "root": "request:napa-county:26-1578",
 "object": {
  "id": "request:napa-county:26-1578",
  "type": "public_records_request",
  "agency_id": "organization:napacounty.gov",
  "agency_label": "Napa County",
  "tracking_id": "26-1578",
  "aliases": [],
  "title": "Regional Measure 4 ballot submittal, withdrawal and County costs",
  "portal_url": "https://countyofnapa.nextrequest.com/requests/26-1578",
  "workbook_entries": [
   {
    "source_row": "sheetrow:1nodXUL3ubvOnCgBwTNlZC2KijmVc6uW70Bpi6iN0Oqw:2035809293:64",
    "reported_status": "Submitted — receipt verified",
    "reported_filed_at_pt": "2026-11-11 10:35:46",
    "most_recent_response_in_sheet_pt": null,
    "agency_response_summary": null,
    "submission_evidence": "https://mail.google.com/mail/u/?authuser=[requester email]#all/1a1cbe5062acc523\nhttps://chatgpt.com/c/01a1ca62-6668-70e1-866f-eb92bf468346",
    "response_evidence": null,
    "subject_connection": "Pedroza / related official actions"
   }
  ],
  "original_text": [
   {
    "source_id": "source:drive:1gbf_4Ia_pK7upqOSZougAUQT9mhamH_d",
    "packet_entry": 67,
    "scope_label": "Available request text",
    "content_ref": "sha256:b154a68a70e2719714af5294cf9850a53f54a1952548e9405eba507853f8888e",
    "verification": "request wording present in supplied packet; filing verified separately"
   }
  ],
  "scope_summaries": [
   {
    "source_id": "source:sheet:1nodXUL3ubvOnCgBwTNlZC2KijmVc6uW70Bpi6iN0Oqw:2035809293",
    "locator": "row 64",
    "representation": "workbook field contains original text or a scope summary; prefer labeled packet and sent items",
    "content_ref": "sha256:b154a68a70e2719714af5294cf9850a53f54a1952548e9405eba507853f8888e"
   }
  ],
  "events": [
   {
    "type": "agency_submission_receipt",
    "at": "2026-11-11T18:35:46.000Z",
    "correspondence_id": "mail:0:1a1cbe5062acc523",
    "source_id": "source:mail:0:1a1cbe5062acc523"
   },
   {
    "type": "agency_release_notice",
    "at": "2026-11-14T20:52:24.000Z",
    "correspondence_id": "correspondence:gmail:1a1dbd533f5aa860",
    "source_id": "gmail:primary:1a1dbd533f5aa860"
   },
   {
    "type": "agency_closure_notice",
    "at": "2026-11-14T20:53:10.000Z",
    "correspondence_id": "correspondence:gmail:1a1dbd5e602c5c2e",
    "source_id": "gmail:primary:1a1dbd5e602c5c2e"
   }
  ],
  "released_document_ids": [
   "document:nextrequest:napa-county:7
… (404993 more characters; the full reply is in the file linked in this row)
```

<a id="call-18"></a>
### 18. First page of a long list

**Returns:** JSON: 3 decisions and "next", the exact body to send for the next page. next = null means done.

**Writes:** nothing

**Contract** (as written; `{{…}}` explained above):

```json
{
 "method": "POST",
 "url": "https://miscsubjects.com/api/jarticles/query",
 "headers": {
  "content-type": "application/json"
 },
 "body": {
  "graph": "pedroza",
  "type": "decision",
  "select": [
   "id",
   "name"
  ],
  "limit": 3
 }
}
```

**curl** (values as sent in the live run):

```bash
curl -sS -X POST -H 'content-type: application/json' --data-binary '{"graph": "pedroza", "type": "decision", "select": ["id", "name"], "limit": 3}' https://miscsubjects.com/api/jarticles/query
```

**Live reply:** HTTP 200, 8779 ms, 35228 bytes, application/json;charset=utf-8, run 2026-12-03T04:01:35+00:00. Expected 200: yes. [Full reply](contracts/replies/18.txt)

```
{
 "graph": "pedroza",
 "query": {
  "graph": "pedroza",
  "type": "decision",
  "select": [
   "id",
   "name"
  ],
  "limit": 3
 },
 "total": 555,
 "returned": 3,
 "items": [
  {
   "id": "dec-2016-05-24-napa-d30",
   "name": "CAYMUS VINEYARDS — Use Permit Major Modification No. P12-00221 & Development Agreement: first reading/intent to adopt the ordinance approving the Development Agreement between Caymus Vineyards and Napa County, and consideration of the Planning Commission's recommendation to approve the use permit modification (Item 9F)",
   "json": "https://api.miscsubjects.com/graph/object.json?id=dec-2016-05-24-napa-d30"
  },
  {
   "id": "dec-2016-10-18-napa-d24",
   "name": "County contribution of $1,000,000 to Ole Health for new facility construction, funded from Tobacco MSA Fund Balance (Item 6GG; approved in principle at Item 9D, Sep 20, 2016) — the largest single county-to-OLE transfer in the record; the facility became the South Napa Campus (300 Hartle Court, D23)",
   "json": "https://api.miscsubjects.com/graph/object.json?id=dec-2016-10-18-napa-d24"
  },
  {
   "id": "dec-2017-01-18-nvta-16-536",
   "name": "Vice Chair Nominating Committee (Karrie Sanderlin) (Pages 103-104)",
   "json": "https://api.miscsubjects.com/graph/object.json?id=dec-2017-01-18-nvta-16-536"
  }
 ],
 "next": {
  "graph": "pedroza",
  "type": "decision",
  "select": [
   "id",
   "name"
  ],
  "limit": 3,
  "offset": 3,
  "at": "30.4106.public"
 },
 "revision": "2f6ed0c247e86b38de965ab61a751cf8dd88647a6b6416d84579fda864e0beb0",
 "live_revision": 4106,
 "coverage": {
  "source": "https://miscsubjects.com/exports/pedroza-canonical.json",
  "scope": "Every retrieved record, source, source-row occurrence, unique row value, and embedded content object in the canonical export; source registry entities and explicit relationships retain source-reported status.",
  "unresolved": [
   {
    "id": "workspace-graph-rows",
    "type": "missing_source_bytes",
    "affected_ref": "sheetrow:19qvPIDzPqq7lLMH2yuBuLHrUeVLhztJfDqcUgxP9PlY:0:73",
    "description": "The totality inventory reports separate workspace graph and staging volumes. Those source files do not appear in the authenticated build workspace searches for napa-graph or pedroza, checked Google Cloud Storage prefixes, connected Drive name searches, or the named checkout. Their inventory rows are available. The underlying workspace datasets and any unlisted sources elsewhere cannot be declared included.",
    "checked": {
… (63995 more characters; the full reply is in the file linked in this row)
```

<a id="call-19"></a>
### 19. Next page (chained from the row above)

**Returns:** JSON: the following 3 decisions. The body is the previous reply's "next", sent unchanged.

**Writes:** nothing

**Contract** (as written; `{{…}}` explained above):

```json
{
 "method": "POST",
 "url": "https://miscsubjects.com/api/jarticles/query",
 "headers": {
  "content-type": "application/json"
 },
 "body": "{{row:18.next}}"
}
```

**curl** (values as sent in the live run):

```bash
curl -sS -X POST -H 'content-type: application/json' --data-binary '{"graph": "pedroza", "type": "decision", "select": ["id", "name"], "limit": 3, "offset": 3, "at": "30.4106.public"}' https://miscsubjects.com/api/jarticles/query
```

**Live reply:** HTTP 200, 3781 ms, 35032 bytes, application/json;charset=utf-8, run 2026-12-03T04:02:14+00:00. Expected 200: yes. [Full reply](contracts/replies/19.txt)

```
{
 "graph": "pedroza",
 "query": {
  "graph": "pedroza",
  "type": "decision",
  "select": [
   "id",
   "name"
  ],
  "limit": 3,
  "offset": 3,
  "at": "30.4106.public"
 },
 "total": 555,
 "returned": 3,
 "items": [
  {
   "id": "dec-2017-01-18-nvta-consent-agenda-items-10-1-",
   "name": "CONSENT AGENDA ITEMS (10.1 - 10.2)",
   "json": "https://api.miscsubjects.com/graph/object.json?id=dec-2017-01-18-nvta-consent-agenda-items-10-1-"
  },
  {
   "id": "dec-2017-01-25-mtc-17-2157",
   "name": "AB 28 (Frazier): Renewal of Caltrans Authority to Assume Responsibility for Approving Highway Projects under the National Environmental Policy Act (NEPA)  Extension of the Federal Highway Administration Delegation of National Environmental Policy Act review to Caltrans.",
   "json": "https://api.miscsubjects.com/graph/object.json?id=dec-2017-01-25-mtc-17-2157"
  },
  {
   "id": "dec-2017-01-25-mtc-17-2158",
   "name": "Transportation Funding: AB 1 (Frazier) / SB 1 (Beall)  $6 billion state transportation funding packages.",
   "json": "https://api.miscsubjects.com/graph/object.json?id=dec-2017-01-25-mtc-17-2158"
  }
 ],
 "next": {
  "graph": "pedroza",
  "type": "decision",
  "select": [
   "id",
   "name"
  ],
  "limit": 3,
  "offset": 6,
  "at": "30.4106.public"
 },
 "revision": "2f6ed0c247e86b38de965ab61a751cf8dd88647a6b6416d84579fda864e0beb0",
 "live_revision": 4106,
 "coverage": {
  "source": "https://miscsubjects.com/exports/pedroza-canonical.json",
  "scope": "Every retrieved record, source, source-row occurrence, unique row value, and embedded content object in the canonical export; source registry entities and explicit relationships retain source-reported status.",
  "unresolved": [
   {
    "id": "workspace-graph-rows",
    "type": "missing_source_bytes",
    "affected_ref": "sheetrow:19qvPIDzPqq7lLMH2yuBuLHrUeVLhztJfDqcUgxP9PlY:0:73",
    "description": "The totality inventory reports separate workspace graph and staging volumes. Those source files do not appear in the authenticated build workspace searches for napa-graph or pedroza, checked Google Cloud Storage prefixes, connected Drive name searches, or the named checkout. Their inventory rows are available. The underlying workspace datasets and any unlisted sources elsewhere cannot be declared included.",
    "checked": {
     "remote_workspace": {
      "queries": [
       "napa-graph",
       "pedroza"
      ],
      "matches": 0
     },
     "cloud_prefixes": [
      [
       "napa",
       0,
     
… (63811 more characters; the full reply is in the file linked in this row)
```

<a id="call-20"></a>
### 20. Read an id found by a search (chained)

**Returns:** JSON: the first hypothesis from row 12, opened in full.

**Writes:** nothing

**Contract** (as written; `{{…}}` explained above):

```json
{
 "method": "GET",
 "url": "https://miscsubjects.com/graph/object.json?id={{row:12.items.0.id|url}}",
 "headers": {},
 "body": null
}
```

**curl** (values as sent in the live run):

```bash
curl -sS -X GET 'https://miscsubjects.com/graph/object.json?id=hypothesis%3Aairport-lease-conflict'
```

**Live reply:** HTTP 200, 384 ms, 52669 bytes, application/json;charset=utf-8, run 2026-12-03T04:01:32+00:00. Expected 200: yes. [Full reply](contracts/replies/20.txt)

```
{
 "graph": "pedroza",
 "public_revision": "80d9bb705d6ee24b2f00281171d062499075de45934c142b1c3609d535e0c60d",
 "root": "hypothesis:airport-lease-conflict",
 "object": {
  "id": "hypothesis:airport-lease-conflict",
  "kind": "hypothesis",
  "name": "Airport FBO lease path — conflict",
  "degree": 1,
  "props": {
   "statement": "The FBO process was undermined from inside: the Grand Jury found a lack of common vision, alleged misuse of closed sessions, and leaks; a federal subpoena then sought the Grand Jury's own investigative material from County Counsel.",
   "source": "AT-07"
  },
  "type": "hypothesis",
  "visibility": "public",
  "provenance": [
   {
    "source_id": "document:napa-working-graph:2026-11-18:bf4d4b449b7a2f09",
    "locator": "objects.jsonl:12567",
    "source_sha256": "3f7ad1835fd44f3c944f251e91162e851fa257011092aa29f42c0cc140af2f3e"
   }
  ],
  "graph_contract": "https://api.miscsubjects.com/graph/pedroza.json",
  "canonical_aliases": [],
  "hash": "9ab916550cd036094b41b2c2e53d7ff53479aa31909a7feca249e6403a8ca0df",
  "json": "https://api.miscsubjects.com/graph/object.json?id=hypothesis%3Aairport-lease-conflict",
  "page": "https://miscsubjects.com/graph/record?id=hypothesis%3Aairport-lease-conflict",
  "relationships": [
   {
    "id": "edge:ebf669841533824fe800dca1cf67fa828600891c876cb13702bec9dddffa94fe",
    "from": "hypothesis:airport-lease-conflict",
    "relation": "alternative_explanation_of",
    "to": "path:airport-lease",
    "provenance": [
     {
      "source_id": "document:napa-working-graph:2026-11-18:bf4d4b449b7a2f09",
      "locator": "edges.jsonl:25029",
      "source_sha256": "60affd36b3bef3d876d06bf627accc3f90cb0af45b6ff1224b48f52e631511c9",
      "source_edge": {
       "src": "hypothesis:airport-lease-conflict",
       "dst": "path:airport-lease",
       "rel": "alternative_explanation_of",
       "date": "",
       "grade": "",
       "source": "graph/inbox/at-07"
      }
     }
    ],
    "evidence_status": "source_record",
    "direction": "out",
    "object": {
     "id": "path:airport-lease",
     "type": "material-path",
     "kind": "material-path",
     "name": "Airport FBO lease path",
     "json": "https://api.miscsubjects.com/graph/object.json?id=path%3Aairport-lease",
     "page": "https://miscsubjects.com/graph/record?id=path%3Aairport-lease"
    }
   },
   {
    "id": "edge:577bf37bac88de320610c5ecb50e5ce9ab1aee91fb7fe95dcff491f2ccd629dc",
    "from": "fact:AT07-F024",
    "relation": "about",
    "t
… (84534 more characters; the full reply is in the file linked in this row)
```

## Level 5

Change the graph. Owner key required; every change to an existing object must send the hash you last read (If-Match).

<a id="call-21"></a>
### 21. A write without the key is refused

**Returns:** JSON {ok:false, error}. Status 401. Nothing is written.

**Writes:** nothing

**Contract** (as written; `{{…}}` explained above):

```json
{
 "method": "POST",
 "url": "https://miscsubjects.com/api/graph/objects",
 "headers": {
  "content-type": "application/json"
 },
 "body": {
  "id": "task:rest-contract-demo-2026-12-02",
  "type": "task"
 }
}
```

**curl** (values as sent in the live run):

```bash
curl -sS -X POST -H 'content-type: application/json' --data-binary '{"id": "task:rest-contract-demo-2026-12-02", "type": "task"}' https://miscsubjects.com/api/graph/objects
```

**Live reply:** HTTP 401, 411 ms, 52 bytes, application/json, run 2026-12-03T04:02:23+00:00. Expected 401: yes. [Full reply](contracts/replies/21.txt)

```
{
 "ok": false,
 "error": "Owner authentication required"
}
```

<a id="call-22"></a>
### 22. Create a private object

**Returns:** JSON with the new object. Status 201. visibility defaults to private if omitted; send "public" to publish.

**Writes:** creates one private task object

**Contract** (as written; `{{…}}` explained above):

```json
{
 "method": "POST",
 "url": "https://miscsubjects.com/api/graph/objects",
 "headers": {
  "x-terminal-key": "{{KEY}}",
  "content-type": "application/json"
 },
 "body": {
  "id": "task:rest-contract-demo-2026-12-02",
  "type": "task",
  "title": "REST contract demonstration",
  "spec": "Shows create, read, edit, transition and delete over REST. Private; never published.",
  "state": "open",
  "visibility": "private"
 }
}
```

**curl** (values as sent in the live run):

```bash
curl -sS -X POST -H "x-terminal-key: $MISC_KEY" -H 'content-type: application/json' --data-binary '{"id": "task:rest-contract-demo-2026-12-02", "type": "task", "title": "REST contract demonstration", "spec": "Shows create, read, edit, transition and delete over REST. Private; never published.", "state": "open", "visibility": "private"}' https://miscsubjects.com/api/graph/objects
```

**Live reply:** HTTP 201, 5542 ms, 651 bytes, application/json;charset=utf-8, run 2026-12-03T04:02:24+00:00. Expected 201: yes. [Full reply](contracts/replies/22.txt)

```
{
 "ok": true,
 "object": {
  "id": "task:rest-contract-demo-2026-12-02",
  "type": "task",
  "title": "REST contract demonstration",
  "spec": "Shows create, read, edit, transition and delete over REST. Private; never published.",
  "state": "open",
  "visibility": "private",
  "created_at": "2026-12-03T04:02:24.890Z",
  "graph_contract": "https://api.miscsubjects.com/graph/pedroza.json",
  "canonical_aliases": [],
  "hash": "9af65b653d3056a88effe0b7627034e117018f5ba86cd6660fcc5b79cec72d99",
  "json": "https://api.miscsubjects.com/graph/object.json?id=task%3Arest-contract-demo-2026-12-02",
  "page": "https://miscsubjects.com/graph/record?id=task%3Arest-contract-demo-2026-12-02"
 },
 "revision": 4107
}
```

<a id="call-23"></a>
### 23. Creating the same id again is refused

**Returns:** JSON error. Status 409: the id exists.

**Writes:** nothing (refused)

**Contract** (as written; `{{…}}` explained above):

```json
{
 "method": "POST",
 "url": "https://miscsubjects.com/api/graph/objects",
 "headers": {
  "x-terminal-key": "{{KEY}}",
  "content-type": "application/json"
 },
 "body": {
  "id": "task:rest-contract-demo-2026-12-02",
  "type": "task",
  "title": "duplicate",
  "spec": "x",
  "state": "open"
 }
}
```

**curl** (values as sent in the live run):

```bash
curl -sS -X POST -H "x-terminal-key: $MISC_KEY" -H 'content-type: application/json' --data-binary '{"id": "task:rest-contract-demo-2026-12-02", "type": "task", "title": "duplicate", "spec": "x", "state": "open"}' https://miscsubjects.com/api/graph/objects
```

**Live reply:** HTTP 409, 3812 ms, 75 bytes, application/json;charset=utf-8, run 2026-12-03T04:02:29+00:00. Expected 409: yes. [Full reply](contracts/replies/23.txt)

```
{
 "ok": false,
 "error": "Object already exists, including retained tombstones"
}
```

<a id="call-24"></a>
### 24. Read it with the key, to get its hash

**Returns:** JSON {object}. object.hash is what every later change must send as If-Match.

**Writes:** nothing

**Contract** (as written; `{{…}}` explained above):

```json
{
 "method": "GET",
 "url": "https://miscsubjects.com/api/graph/objects/task%3Arest-contract-demo-2026-12-02",
 "headers": {
  "x-terminal-key": "{{KEY}}"
 },
 "body": null
}
```

**curl** (values as sent in the live run):

```bash
curl -sS -X GET -H "x-terminal-key: $MISC_KEY" https://miscsubjects.com/api/graph/objects/task%3Arest-contract-demo-2026-12-02
```

**Live reply:** HTTP 200, 276 ms, 625 bytes, application/json;charset=utf-8, run 2026-12-03T04:03:04+00:00. Expected 200: yes. [Full reply](contracts/replies/24.txt)

```
{
 "object": {
  "id": "task:rest-contract-demo-2026-12-02",
  "type": "task",
  "title": "REST contract demonstration",
  "spec": "Shows create, read, edit, transition and delete over REST. Private; never published.",
  "state": "open",
  "visibility": "private",
  "created_at": "2026-12-03T04:02:24.890Z",
  "graph_contract": "https://api.miscsubjects.com/graph/pedroza.json",
  "canonical_aliases": [],
  "hash": "9af65b653d3056a88effe0b7627034e117018f5ba86cd6660fcc5b79cec72d99",
  "json": "https://api.miscsubjects.com/graph/object.json?id=task%3Arest-contract-demo-2026-12-02",
  "page": "https://miscsubjects.com/graph/record?id=task%3Arest-contract-demo-2026-12-02"
 }
}
```

<a id="call-25"></a>
### 25. Edit a field

**Returns:** JSON with the edited object. The edit, its reason and the previous hash are added to history.

**Writes:** edits the private task

**Contract** (as written; `{{…}}` explained above):

```json
{
 "method": "PATCH",
 "url": "https://miscsubjects.com/api/graph/objects/task%3Arest-contract-demo-2026-12-02",
 "headers": {
  "x-terminal-key": "{{KEY}}",
  "content-type": "application/json",
  "if-match": "{{row:24.object.hash}}"
 },
 "body": {
  "set": {
   "spec": "Edited over REST with If-Match."
  },
  "reason": "Demonstrate a conditional edit"
 }
}
```

**curl** (values as sent in the live run):

```bash
curl -sS -X PATCH -H "x-terminal-key: $MISC_KEY" -H 'content-type: application/json' -H 'if-match: 9af65b653d3056a88effe0b7627034e117018f5ba86cd6660fcc5b79cec72d99' --data-binary '{"set": {"spec": "Edited over REST with If-Match."}, "reason": "Demonstrate a conditional edit"}' https://miscsubjects.com/api/graph/objects/task%3Arest-contract-demo-2026-12-02
```

**Live reply:** HTTP 200, 3456 ms, 1064 bytes, application/json;charset=utf-8, run 2026-12-03T04:03:04+00:00. Expected 200: yes. [Full reply](contracts/replies/25.txt)

```
{
 "ok": true,
 "object": {
  "id": "task:rest-contract-demo-2026-12-02",
  "type": "task",
  "title": "REST contract demonstration",
  "spec": "Edited over REST with If-Match.",
  "state": "open",
  "visibility": "private",
  "created_at": "2026-12-03T04:02:24.890Z",
  "history": [
   {
    "action": "edit",
    "at": "2026-12-03T04:03:05.522Z",
    "reason": "Demonstrate a conditional edit",
    "previous_hash": "9af65b653d3056a88effe0b7627034e117018f5ba86cd6660fcc5b79cec72d99",
    "previous": {
     "id": "task:rest-contract-demo-2026-12-02",
     "type": "task",
     "title": "REST contract demonstration",
     "spec": "Shows create, read, edit, transition and delete over REST. Private; never published.",
     "state": "open",
     "visibility": "private",
     "created_at": "2026-12-03T04:02:24.890Z"
    }
   }
  ],
  "graph_contract": "https://api.miscsubjects.com/graph/pedroza.json",
  "canonical_aliases": [],
  "hash": "e149f6e1f222f3bf715a0c3606db069adc9c1c75bde53e6b56447ae250956b90",
  "json": "https://api.miscsubjects.com/graph/object.json?id=task%3Arest-contract-demo-2026-12-02",
  "page": "https://miscsubjects.com/graph/record?id=task%3Arest-contract-demo-2026-12-02"
 },
 "revision": 4109
}
```

<a id="call-26"></a>
### 26. Edit with an old hash is refused

**Returns:** JSON error. Status 412: someone changed it since you read it. Read again, then resend.

**Writes:** nothing (refused)

**Contract** (as written; `{{…}}` explained above):

```json
{
 "method": "PATCH",
 "url": "https://miscsubjects.com/api/graph/objects/task%3Arest-contract-demo-2026-12-02",
 "headers": {
  "x-terminal-key": "{{KEY}}",
  "content-type": "application/json",
  "if-match": "{{row:24.object.hash}}"
 },
 "body": {
  "set": {
   "spec": "stale"
  },
  "reason": "stale hash"
 }
}
```

**curl** (values as sent in the live run):

```bash
curl -sS -X PATCH -H "x-terminal-key: $MISC_KEY" -H 'content-type: application/json' -H 'if-match: 9af65b653d3056a88effe0b7627034e117018f5ba86cd6660fcc5b79cec72d99' --data-binary '{"set": {"spec": "stale"}, "reason": "stale hash"}' https://miscsubjects.com/api/graph/objects/task%3Arest-contract-demo-2026-12-02
```

**Live reply:** HTTP 412, 2225 ms, 63 bytes, application/json;charset=utf-8, run 2026-12-03T04:03:08+00:00. Expected 412: yes. [Full reply](contracts/replies/26.txt)

```
{
 "ok": false,
 "error": "If-Match must be the current object hash"
}
```

<a id="call-27"></a>
### 27. Read again for the current hash

**Returns:** JSON {object} with the new hash.

**Writes:** nothing

**Contract** (as written; `{{…}}` explained above):

```json
{
 "method": "GET",
 "url": "https://miscsubjects.com/api/graph/objects/task%3Arest-contract-demo-2026-12-02",
 "headers": {
  "x-terminal-key": "{{KEY}}"
 },
 "body": null
}
```

**curl** (values as sent in the live run):

```bash
curl -sS -X GET -H "x-terminal-key: $MISC_KEY" https://miscsubjects.com/api/graph/objects/task%3Arest-contract-demo-2026-12-02
```

**Live reply:** HTTP 200, 3144 ms, 1038 bytes, application/json;charset=utf-8, run 2026-12-03T04:03:20+00:00. Expected 200: yes. [Full reply](contracts/replies/27.txt)

```
{
 "object": {
  "id": "task:rest-contract-demo-2026-12-02",
  "type": "task",
  "title": "REST contract demonstration",
  "spec": "Edited over REST with If-Match.",
  "state": "open",
  "visibility": "private",
  "created_at": "2026-12-03T04:02:24.890Z",
  "history": [
   {
    "action": "edit",
    "at": "2026-12-03T04:03:05.522Z",
    "reason": "Demonstrate a conditional edit",
    "previous_hash": "9af65b653d3056a88effe0b7627034e117018f5ba86cd6660fcc5b79cec72d99",
    "previous": {
     "id": "task:rest-contract-demo-2026-12-02",
     "type": "task",
     "title": "REST contract demonstration",
     "spec": "Shows create, read, edit, transition and delete over REST. Private; never published.",
     "state": "open",
     "visibility": "private",
     "created_at": "2026-12-03T04:02:24.890Z"
    }
   }
  ],
  "graph_contract": "https://api.miscsubjects.com/graph/pedroza.json",
  "canonical_aliases": [],
  "hash": "e149f6e1f222f3bf715a0c3606db069adc9c1c75bde53e6b56447ae250956b90",
  "json": "https://api.miscsubjects.com/graph/object.json?id=task%3Arest-contract-demo-2026-12-02",
  "page": "https://miscsubjects.com/graph/record?id=task%3Arest-contract-demo-2026-12-02"
 }
}
```

<a id="call-28"></a>
### 28. Move a task to its next state

**Returns:** JSON: the task, now taken by the named worker. Allowed moves: take, release, complete (needs evidence), reopen.

**Writes:** changes the task state open -> taken

**Contract** (as written; `{{…}}` explained above):

```json
{
 "method": "POST",
 "url": "https://miscsubjects.com/api/graph/tasks/task%3Arest-contract-demo-2026-12-02",
 "headers": {
  "x-terminal-key": "{{KEY}}",
  "content-type": "application/json",
  "if-match": "{{row:27.object.hash}}"
 },
 "body": {
  "action": "take",
  "worker": "rest-contract-demo"
 }
}
```

**curl** (values as sent in the live run):

```bash
curl -sS -X POST -H "x-terminal-key: $MISC_KEY" -H 'content-type: application/json' -H 'if-match: e149f6e1f222f3bf715a0c3606db069adc9c1c75bde53e6b56447ae250956b90' --data-binary '{"action": "take", "worker": "rest-contract-demo"}' https://miscsubjects.com/api/graph/tasks/task%3Arest-contract-demo-2026-12-02
```

**Live reply:** HTTP 200, 13169 ms, 1189 bytes, application/json;charset=utf-8, run 2026-12-03T04:03:23+00:00. Expected 200: yes. [Full reply](contracts/replies/28.txt)

```
{
 "ok": true,
 "object": {
  "id": "task:rest-contract-demo-2026-12-02",
  "type": "task",
  "title": "REST contract demonstration",
  "spec": "Edited over REST with If-Match.",
  "state": "taken",
  "visibility": "private",
  "created_at": "2026-12-03T04:02:24.890Z",
  "history": [
   {
    "action": "edit",
    "at": "2026-12-03T04:03:05.522Z",
    "reason": "Demonstrate a conditional edit",
    "previous_hash": "9af65b653d3056a88effe0b7627034e117018f5ba86cd6660fcc5b79cec72d99",
    "previous": {
     "id": "task:rest-contract-demo-2026-12-02",
     "type": "task",
     "title": "REST contract demonstration",
     "spec": "Shows create, read, edit, transition and delete over REST. Private; never published.",
     "state": "open",
     "visibility": "private",
     "created_at": "2026-12-03T04:02:24.890Z"
    }
   },
   {
    "action": "take",
    "at": "2026-12-03T04:03:34.313Z",
    "worker": "rest-contract-demo",
    "evidence": []
   }
  ],
  "worker": "rest-contract-demo",
  "graph_contract": "https://api.miscsubjects.com/graph/pedroza.json",
  "canonical_aliases": [],
  "hash": "ec26b22a9d906589ea7906a1d4e7a1c10e7ef8333fe11ca0918df72380cb8901",
  "json": "https://api.miscsubjects.com/graph/object.json?id=task%3Arest-contract-demo-2026-12-02",
  "page": "https://miscsubjects.com/graph/record?id=task%3Arest-contract-demo-2026-12-02"
 },
 "revision": 4111
}
```

<a id="call-29"></a>
### 29. Read again for the current hash

**Returns:** JSON {object} with the new hash.

**Writes:** nothing

**Contract** (as written; `{{…}}` explained above):

```json
{
 "method": "GET",
 "url": "https://miscsubjects.com/api/graph/objects/task%3Arest-contract-demo-2026-12-02",
 "headers": {
  "x-terminal-key": "{{KEY}}"
 },
 "body": null
}
```

**curl** (values as sent in the live run):

```bash
curl -sS -X GET -H "x-terminal-key: $MISC_KEY" https://miscsubjects.com/api/graph/objects/task%3Arest-contract-demo-2026-12-02
```

**Live reply:** HTTP 200, 3255 ms, 1163 bytes, application/json;charset=utf-8, run 2026-12-03T04:03:37+00:00. Expected 200: yes. [Full reply](contracts/replies/29.txt)

```
{
 "object": {
  "id": "task:rest-contract-demo-2026-12-02",
  "type": "task",
  "title": "REST contract demonstration",
  "spec": "Edited over REST with If-Match.",
  "state": "taken",
  "visibility": "private",
  "created_at": "2026-12-03T04:02:24.890Z",
  "history": [
   {
    "action": "edit",
    "at": "2026-12-03T04:03:05.522Z",
    "reason": "Demonstrate a conditional edit",
    "previous_hash": "9af65b653d3056a88effe0b7627034e117018f5ba86cd6660fcc5b79cec72d99",
    "previous": {
     "id": "task:rest-contract-demo-2026-12-02",
     "type": "task",
     "title": "REST contract demonstration",
     "spec": "Shows create, read, edit, transition and delete over REST. Private; never published.",
     "state": "open",
     "visibility": "private",
     "created_at": "2026-12-03T04:02:24.890Z"
    }
   },
   {
    "action": "take",
    "at": "2026-12-03T04:03:34.313Z",
    "worker": "rest-contract-demo",
    "evidence": []
   }
  ],
  "worker": "rest-contract-demo",
  "graph_contract": "https://api.miscsubjects.com/graph/pedroza.json",
  "canonical_aliases": [],
  "hash": "ec26b22a9d906589ea7906a1d4e7a1c10e7ef8333fe11ca0918df72380cb8901",
  "json": "https://api.miscsubjects.com/graph/object.json?id=task%3Arest-contract-demo-2026-12-02",
  "page": "https://miscsubjects.com/graph/record?id=task%3Arest-contract-demo-2026-12-02"
 }
}
```

<a id="call-30"></a>
### 30. Delete (tombstone)

**Returns:** JSON. The object disappears from every reader; its history is kept.

**Writes:** tombstones the private task

**Contract** (as written; `{{…}}` explained above):

```json
{
 "method": "DELETE",
 "url": "https://miscsubjects.com/api/graph/objects/task%3Arest-contract-demo-2026-12-02",
 "headers": {
  "x-terminal-key": "{{KEY}}",
  "if-match": "{{row:29.object.hash}}"
 },
 "body": null
}
```

**curl** (values as sent in the live run):

```bash
curl -sS -X DELETE -H "x-terminal-key: $MISC_KEY" -H 'if-match: ec26b22a9d906589ea7906a1d4e7a1c10e7ef8333fe11ca0918df72380cb8901' https://miscsubjects.com/api/graph/objects/task%3Arest-contract-demo-2026-12-02
```

**Live reply:** HTTP 200, 3495 ms, 84 bytes, application/json;charset=utf-8, run 2026-12-03T04:04:41+00:00. Expected 200: yes. [Full reply](contracts/replies/30.txt)

```
{
 "ok": true,
 "id": "task:rest-contract-demo-2026-12-02",
 "deleted": true,
 "revision": 4115
}
```

## Level 6

Write, change, publish and delete articles on miscsubjects.com. Owner key required; same hash rule.

<a id="call-31"></a>
### 31. Article writes without the key are refused

**Returns:** JSON {error}. Status 401.

**Writes:** nothing

**Contract** (as written; `{{…}}` explained above):

```json
{
 "method": "POST",
 "url": "https://miscsubjects.com/api/jarticles",
 "headers": {
  "content-type": "application/json"
 },
 "body": {
  "slug": "pedroza-graph-rest-contracts",
  "title": "x"
 }
}
```

**curl** (values as sent in the live run):

```bash
curl -sS -X POST -H 'content-type: application/json' --data-binary '{"slug": "pedroza-graph-rest-contracts", "title": "x"}' https://miscsubjects.com/api/jarticles
```

**Live reply:** HTTP 401, 208 ms, 33 bytes, application/json, run 2026-12-03T04:05:36+00:00. Expected 401: yes. [Full reply](contracts/replies/31.txt)

```
{
 "error": "terminal key required"
}
```

<a id="call-32"></a>
### 32. Create an article (draft)

**Returns:** JSON: the saved article with its hash and version. Status 201. Status 409 if the slug exists.

**Writes:** creates article pedroza-graph-rest-contracts as draft

**Contract** (as written; `{{…}}` explained above):

```json
{
 "method": "POST",
 "url": "https://miscsubjects.com/api/jarticles",
 "headers": {
  "x-terminal-key": "{{KEY}}",
  "content-type": "application/json"
 },
 "body": {
  "slug": "pedroza-graph-rest-contracts",
  "title": "The Pedroza graph over REST: every call, with its reply",
  "kind": "procedure",
  "status": "draft",
  "summary": "How to read, search, walk and change the Pedroza / Napa graph with plain HTTP calls, from a browser, curl or a Google Sheet. No programming needed.",
  "tags": [
   "pedroza",
   "napa",
   "graph",
   "rest",
   "api"
  ],
  "facts": {
   "contract_json": "https://miscsubjects.com/graph/pedroza.json",
   "contract_text": "https://miscsubjects.com/graph/pedroza.txt?view=contract",
   "durable_copy": "https://github.com/massoumicyrus/pedroza-open-graph",
   "all_calls_with_replies": "https://github.com/massoumicyrus/pedroza-open-graph/blob/main/CONTRACTS.md",
   "read_key_needed": false,
   "write_key_needed": true
  },
  "card_fields": [
   "contract_json",
   "durable_copy"
  ],
  "body": [
   "The graph answers plain HTTP calls. Reading needs no account and no key. Changing it needs the owner key and the hash of the version you read.",
   "## Start here\n\n`GET https://miscsubjects.com/graph/pedroza.json` returns a JSON document that lists every operation, its method, path and body, and the vocabulary of types and relations.",
   {
    "type": "json",
    "ref": "#facts",
    "title": "Where everything is"
   }
  ],
  "sources": [
   {
    "url": "https://raw.githubusercontent.com/massoumicyrus/pedroza-open-graph/main/GUIDE.md",
    "title": "Pedroza open graph: guide",
    "publisher": "GitHub: massoumicyrus/pedroza-open-graph",
    "source_type": "dataset",
    "quote": "You don't need an account or a password."
   }
  ]
 }
}
```

**curl** (values as sent in the live run):

```bash
curl -sS -X POST -H "x-terminal-key: $MISC_KEY" -H 'content-type: application/json' --data-binary '{"slug": "pedroza-graph-rest-contracts", "title": "The Pedroza graph over REST: every call, with its reply", "kind": "procedure", "status": "draft", "summary": "How to read, search, walk and change the Pedroza / Napa graph with plain HTTP calls, from a browser, curl or a Google Sheet. No programming needed.", "tags": ["pedroza", "napa", "graph", "rest", "api"], "facts": {"contract_json": "https://miscsubjects.com/graph/pedroza.json", "contract_text": "https://miscsubjects.com/graph/pedroza.txt?view=contract", "durable_copy": "https://github.com/massoumicyrus/pedroza-open-graph", "all_calls_with_replies": "https://github.com/massoumicyrus/pedroza-open-graph/blob/main/CONTRACTS.md", "read_key_needed": false, "write_key_needed": true}, "card_fields": ["contract_json", "durable_copy"], "body": ["The graph answers plain HTTP calls. Reading needs no account and no key. Changing it needs the owner key and the hash of the version you read.", "## Start here\n\n`GET https://miscsubjects.com/graph/pedroza.json` returns a JSON document that lists every operation, its method, path and body, and the vocabulary of types and relations.", {"type": "json", "ref": "#facts", "title": "Where everything is"}], "sources": [{"url": "https://raw.githubusercontent.com/massoumicyrus/pedroza-open-graph/main/GUIDE.md", "title": "Pedroza open graph: guide", "publisher": "GitHub: massoumicyrus/pedroza-open-graph", "source_type": "dataset", "quote": "You don'\''t need an account or a password."}]}' https://miscsubjects.com/api/jarticles
```

**Live reply:** HTTP 201, 608 ms, 297 bytes, application/json; charset=utf-8, run 2026-12-03T04:05:36+00:00. Expected 201: yes. [Full reply](contracts/replies/32.txt)

```
{
 "added": "pedroza-graph-rest-contracts",
 "hash": "fbfbf5dbf8e86bcabf67cb501567d64eb87a5fdeba75a3577e318cc84b510dd4",
 "version": 1,
 "page": "https://miscsubjects.com/a/pedroza-graph-rest-contracts",
 "json": "https://miscsubjects.com/a/pedroza-graph-rest-contracts.json",
 "links": []
}
```

<a id="call-33"></a>
### 33. Read it whole, with its hash

**Returns:** JSON {record, hash, validation, links, page, calls}. hash is the If-Match for the next change.

**Writes:** nothing

**Contract** (as written; `{{…}}` explained above):

```json
{
 "method": "GET",
 "url": "https://miscsubjects.com/api/jarticles/pedroza-graph-rest-contracts",
 "headers": {
  "x-terminal-key": "{{KEY}}"
 },
 "body": null
}
```

**curl** (values as sent in the live run):

```bash
curl -sS -X GET -H "x-terminal-key: $MISC_KEY" https://miscsubjects.com/api/jarticles/pedroza-graph-rest-contracts
```

**Live reply:** HTTP 200, 436 ms, 5348 bytes, application/json; charset=utf-8, run 2026-12-03T04:05:37+00:00. Expected 200: yes. [Full reply](contracts/replies/33.txt)

```
{
 "record": {
  "schema": "jarticle/1",
  "status": "draft",
  "slug": "pedroza-graph-rest-contracts",
  "title": "The Pedroza graph over REST: every call, with its reply",
  "kind": "procedure",
  "summary": "How to read, search, walk and change the Pedroza / Napa graph with plain HTTP calls, from a browser, curl or a Google Sheet. No programming needed.",
  "tags": [
   "pedroza",
   "napa",
   "graph",
   "rest",
   "api"
  ],
  "facts": {
   "contract_json": "https://miscsubjects.com/graph/pedroza.json",
   "contract_text": "https://miscsubjects.com/graph/pedroza.txt?view=contract",
   "durable_copy": "https://github.com/massoumicyrus/pedroza-open-graph",
   "all_calls_with_replies": "https://github.com/massoumicyrus/pedroza-open-graph/blob/main/CONTRACTS.md",
   "read_key_needed": false,
   "write_key_needed": true
  },
  "card_fields": [
   "contract_json",
   "durable_copy"
  ],
  "body": [
   "The graph answers plain HTTP calls. Reading needs no account and no key. Changing it needs the owner key and the hash of the version you read.",
   "## Start here\n\n`GET https://miscsubjects.com/graph/pedroza.json` returns a JSON document that lists every operation, its method, path and body, and the vocabulary of types and relations.",
   {
    "type": "json",
    "ref": "#facts",
    "title": "Where everything is"
   }
  ],
  "sources": [
   {
    "id": "s1",
    "url": "https://raw.githubusercontent.com/massoumicyrus/pedroza-open-graph/main/GUIDE.md",
    "title": "Pedroza open graph: guide",
    "publisher": "GitHub: massoumicyrus/pedroza-open-graph",
    "source_type": "dataset",
    "quote": "You don't need an account or a password.",
    "quote_sha256": "23ae6395380d45bd4ff6184f9ee9f030fe457e0ff2d4a3500d65053a46526802"
   }
  ],
  "type": "article",
  "created": "2026-12-03T04:05:36.977Z",
  "updated": "2026-12-03T04:05:36.977Z",
  "version": 1,
  "hash": "fbfbf5dbf8e86bcabf67cb501567d64eb87a5fdeba75a3577e318cc84b510dd4"
 },
 "hash": "fbfbf5dbf8e86bcabf67cb501567d64eb87a5fdeba75a3577e318cc84b510dd4",
 "validation": {
  "ok": true,
  "errors": []
 },
 "links": [],
 "page": "https://miscsubjects.com/a/pedroza-graph-rest-contracts",
 "calls": [
  {
   "what": "this article as a page (no key)",
   "method": "GET",
   "url": "https://miscsubjects.com/a/pedroza-graph-rest-contracts",
   "headers": {}
  },
  {
   "what": "this article as its object (no key)",
   "method": "GET",
   "url": "https://miscsubjects.com/a/pedroza-graph-rest-contracts.json",
   "h
… (2386 more characters; the full reply is in the file linked in this row)
```

<a id="call-34"></a>
### 34. Add a paragraph

**Returns:** JSON {changed, ops, hash, version, page}. Ops: set, merge, delete, append, insert, move.

**Writes:** edits the draft

**Contract** (as written; `{{…}}` explained above):

```json
{
 "method": "PATCH",
 "url": "https://miscsubjects.com/api/jarticles/pedroza-graph-rest-contracts",
 "headers": {
  "x-terminal-key": "{{KEY}}",
  "content-type": "application/json",
  "if-match": "{{row:33.hash}}"
 },
 "body": {
  "ops": [
   {
    "op": "append",
    "path": "body",
    "value": "## Every call\n\nEach call, from the simplest file read to publishing an article, is listed with its exact request and the reply it returned in [CONTRACTS.md](https://github.com/massoumicyrus/pedroza-open-graph/blob/main/CONTRACTS.md). Calls are grouped in six levels; levels 1–4 need no key."
   }
  ]
 }
}
```

**curl** (values as sent in the live run):

```bash
curl -sS -X PATCH -H "x-terminal-key: $MISC_KEY" -H 'content-type: application/json' -H 'if-match: fbfbf5dbf8e86bcabf67cb501567d64eb87a5fdeba75a3577e318cc84b510dd4' --data-binary '{"ops": [{"op": "append", "path": "body", "value": "## Every call\n\nEach call, from the simplest file read to publishing an article, is listed with its exact request and the reply it returned in [CONTRACTS.md](https://github.com/massoumicyrus/pedroza-open-graph/blob/main/CONTRACTS.md). Calls are grouped in six levels; levels 1–4 need no key."}]}' https://miscsubjects.com/api/jarticles/pedroza-graph-rest-contracts
```

**Live reply:** HTTP 200, 614 ms, 222 bytes, application/json; charset=utf-8, run 2026-12-03T04:05:37+00:00. Expected 200: yes. [Full reply](contracts/replies/34.txt)

```
{
 "changed": "pedroza-graph-rest-contracts",
 "ops": 1,
 "hash": "bafcb711f9f790d8e895b1bcb92208d321497197897b65f756161c38a1e66b5e",
 "version": 2,
 "page": "https://miscsubjects.com/a/pedroza-graph-rest-contracts"
}
```

<a id="call-35"></a>
### 35. Change with an old hash is refused

**Returns:** JSON {error, hash}. Status 412. The reply carries the current hash.

**Writes:** nothing (refused)

**Contract** (as written; `{{…}}` explained above):

```json
{
 "method": "PATCH",
 "url": "https://miscsubjects.com/api/jarticles/pedroza-graph-rest-contracts",
 "headers": {
  "x-terminal-key": "{{KEY}}",
  "content-type": "application/json",
  "if-match": "{{row:33.hash}}"
 },
 "body": {
  "ops": [
   {
    "op": "set",
    "path": "title",
    "value": "stale"
   }
  ]
 }
}
```

**curl** (values as sent in the live run):

```bash
curl -sS -X PATCH -H "x-terminal-key: $MISC_KEY" -H 'content-type: application/json' -H 'if-match: fbfbf5dbf8e86bcabf67cb501567d64eb87a5fdeba75a3577e318cc84b510dd4' --data-binary '{"ops": [{"op": "set", "path": "title", "value": "stale"}]}' https://miscsubjects.com/api/jarticles/pedroza-graph-rest-contracts
```

**Live reply:** HTTP 412, 296 ms, 139 bytes, application/json; charset=utf-8, run 2026-12-03T04:05:38+00:00. Expected 412: yes. [Full reply](contracts/replies/35.txt)

```
{
 "error": "stale: the article changed since you read it",
 "hash": "bafcb711f9f790d8e895b1bcb92208d321497197897b65f756161c38a1e66b5e"
}
```

<a id="call-36"></a>
### 36. Read one piece

**Returns:** JSON {value, piece_hash, hash}: one field only.

**Writes:** nothing

**Contract** (as written; `{{…}}` explained above):

```json
{
 "method": "GET",
 "url": "https://miscsubjects.com/api/jarticles/pedroza-graph-rest-contracts/at?path=facts.contract_json",
 "headers": {
  "x-terminal-key": "{{KEY}}"
 },
 "body": null
}
```

**curl** (values as sent in the live run):

```bash
curl -sS -X GET -H "x-terminal-key: $MISC_KEY" 'https://miscsubjects.com/api/jarticles/pedroza-graph-rest-contracts/at?path=facts.contract_json'
```

**Live reply:** HTTP 200, 211 ms, 315 bytes, application/json; charset=utf-8, run 2026-12-03T04:05:38+00:00. Expected 200: yes. [Full reply](contracts/replies/36.txt)

```
{
 "slug": "pedroza-graph-rest-contracts",
 "path": "facts.contract_json",
 "exists": true,
 "value": "https://miscsubjects.com/graph/pedroza.json",
 "piece_hash": "cb74c881af04cc3f28c676a305c2425c335b3c802fdd62fee882bae9459a20c7",
 "hash": "bafcb711f9f790d8e895b1bcb92208d321497197897b65f756161c38a1e66b5e"
}
```

<a id="call-37"></a>
### 37. Check every source quote

**Returns:** JSON: each source fetched; quote_found true/false and snapshot_sha256 stored.

**Writes:** stores source snapshots on the article

**Contract** (as written; `{{…}}` explained above):

```json
{
 "method": "POST",
 "url": "https://miscsubjects.com/api/jarticles/pedroza-graph-rest-contracts/verify",
 "headers": {
  "x-terminal-key": "{{KEY}}",
  "content-type": "application/json"
 },
 "body": {}
}
```

**curl** (values as sent in the live run):

```bash
curl -sS -X POST -H "x-terminal-key: $MISC_KEY" -H 'content-type: application/json' --data-binary '{}' https://miscsubjects.com/api/jarticles/pedroza-graph-rest-contracts/verify
```

**Live reply:** HTTP 200, 713 ms, 504 bytes, application/json; charset=utf-8, run 2026-12-03T04:05:39+00:00. Expected 200: yes. [Full reply](contracts/replies/37.txt)

```
{
 "slug": "pedroza-graph-rest-contracts",
 "hash": "30ce318ebc532ee2cc13fd1bb3fbe8b8045b956074552a908545bf364be09fa8",
 "sources": [
  {
   "id": "s1",
   "url": "https://raw.githubusercontent.com/massoumicyrus/pedroza-open-graph/main/GUIDE.md",
   "http_status": 200,
   "snapshot_sha256": "6f79973eb09bacd368e9cc3e5084a92611288c5d8f66e328a3a104755d160620",
   "quote_sha256": "23ae6395380d45bd4ff6184f9ee9f030fe457e0ff2d4a3500d65053a46526802",
   "quote_found": true
  }
 ]
}
```

<a id="call-38"></a>
### 38. Read again for the current hash

**Returns:** JSON with the hash after verify.

**Writes:** nothing

**Contract** (as written; `{{…}}` explained above):

```json
{
 "method": "GET",
 "url": "https://miscsubjects.com/api/jarticles/pedroza-graph-rest-contracts",
 "headers": {
  "x-terminal-key": "{{KEY}}"
 },
 "body": null
}
```

**curl** (values as sent in the live run):

```bash
curl -sS -X GET -H "x-terminal-key: $MISC_KEY" https://miscsubjects.com/api/jarticles/pedroza-graph-rest-contracts
```

**Live reply:** HTTP 200, 266 ms, 5887 bytes, application/json; charset=utf-8, run 2026-12-03T04:05:39+00:00. Expected 200: yes. [Full reply](contracts/replies/38.txt)

```
{
 "record": {
  "schema": "jarticle/1",
  "status": "draft",
  "slug": "pedroza-graph-rest-contracts",
  "title": "The Pedroza graph over REST: every call, with its reply",
  "kind": "procedure",
  "summary": "How to read, search, walk and change the Pedroza / Napa graph with plain HTTP calls, from a browser, curl or a Google Sheet. No programming needed.",
  "tags": [
   "pedroza",
   "napa",
   "graph",
   "rest",
   "api"
  ],
  "facts": {
   "contract_json": "https://miscsubjects.com/graph/pedroza.json",
   "contract_text": "https://miscsubjects.com/graph/pedroza.txt?view=contract",
   "durable_copy": "https://github.com/massoumicyrus/pedroza-open-graph",
   "all_calls_with_replies": "https://github.com/massoumicyrus/pedroza-open-graph/blob/main/CONTRACTS.md",
   "read_key_needed": false,
   "write_key_needed": true
  },
  "card_fields": [
   "contract_json",
   "durable_copy"
  ],
  "body": [
   "The graph answers plain HTTP calls. Reading needs no account and no key. Changing it needs the owner key and the hash of the version you read.",
   "## Start here\n\n`GET https://miscsubjects.com/graph/pedroza.json` returns a JSON document that lists every operation, its method, path and body, and the vocabulary of types and relations.",
   {
    "type": "json",
    "ref": "#facts",
    "title": "Where everything is"
   },
   "## Every call\n\nEach call, from the simplest file read to publishing an article, is listed with its exact request and the reply it returned in [CONTRACTS.md](https://github.com/massoumicyrus/pedroza-open-graph/blob/main/CONTRACTS.md). Calls are grouped in six levels; levels 1–4 need no key."
  ],
  "sources": [
   {
    "id": "s1",
    "url": "https://raw.githubusercontent.com/massoumicyrus/pedroza-open-graph/main/GUIDE.md",
    "title": "Pedroza open graph: guide",
    "publisher": "GitHub: massoumicyrus/pedroza-open-graph",
    "source_type": "dataset",
    "quote": "You don't need an account or a password.",
    "quote_sha256": "23ae6395380d45bd4ff6184f9ee9f030fe457e0ff2d4a3500d65053a46526802",
    "http_status": 200,
    "snapshot_sha256": "6f79973eb09bacd368e9cc3e5084a92611288c5d8f66e328a3a104755d160620",
    "snapshot_bytes": 7796,
    "quote_found": true,
    "verified_at": "2026-12-03T04:05:39.358Z"
   }
  ],
  "type": "article",
  "created": "2026-12-03T04:05:36.977Z",
  "updated": "2026-12-03T04:05:39.358Z",
  "version": 3,
  "hash": "30ce318ebc532ee2cc13fd1bb3fbe8b8045b956074552a908545bf364be09fa8"
 },
 "hash": "30ce318ebc5
… (2900 more characters; the full reply is in the file linked in this row)
```

<a id="call-39"></a>
### 39. Publish

**Returns:** JSON {changed, hash, page}. The page is now public.

**Writes:** publishes the article

**Contract** (as written; `{{…}}` explained above):

```json
{
 "method": "PATCH",
 "url": "https://miscsubjects.com/api/jarticles/pedroza-graph-rest-contracts",
 "headers": {
  "x-terminal-key": "{{KEY}}",
  "content-type": "application/json",
  "if-match": "{{row:38.hash}}"
 },
 "body": {
  "ops": [
   {
    "op": "set",
    "path": "status",
    "value": "published"
   }
  ]
 }
}
```

**curl** (values as sent in the live run):

```bash
curl -sS -X PATCH -H "x-terminal-key: $MISC_KEY" -H 'content-type: application/json' -H 'if-match: 30ce318ebc532ee2cc13fd1bb3fbe8b8045b956074552a908545bf364be09fa8' --data-binary '{"ops": [{"op": "set", "path": "status", "value": "published"}]}' https://miscsubjects.com/api/jarticles/pedroza-graph-rest-contracts
```

**Live reply:** HTTP 200, 633 ms, 222 bytes, application/json; charset=utf-8, run 2026-12-03T04:05:40+00:00. Expected 200: yes. [Full reply](contracts/replies/39.txt)

```
{
 "changed": "pedroza-graph-rest-contracts",
 "ops": 1,
 "hash": "b9968c58b257748c30d29283151865b123e5d6547cd484a4798e3edec01127b4",
 "version": 4,
 "page": "https://miscsubjects.com/a/pedroza-graph-rest-contracts"
}
```

<a id="call-40"></a>
### 40. Anyone reads the published article as JSON

**Returns:** JSON: the published article. No key.

**Writes:** nothing

**Contract** (as written; `{{…}}` explained above):

```json
{
 "method": "GET",
 "url": "https://miscsubjects.com/a/pedroza-graph-rest-contracts.json",
 "headers": {},
 "body": null
}
```

**curl** (values as sent in the live run):

```bash
curl -sS -X GET https://miscsubjects.com/a/pedroza-graph-rest-contracts.json
```

**Live reply:** HTTP 200, 313 ms, 9690 bytes, application/json; charset=utf-8, run 2026-12-03T04:05:40+00:00. Expected 200: yes. [Full reply](contracts/replies/40.txt)

```
{
 "schema": "https://miscsubjects.com/schemas/jarticle.json",
 "status": "published",
 "slug": "pedroza-graph-rest-contracts",
 "title": "The Pedroza graph over REST: every call, with its reply",
 "kind": "procedure",
 "summary": "How to read, search, walk and change the Pedroza / Napa graph with plain HTTP calls, from a browser, curl or a Google Sheet. No programming needed.",
 "tags": [
  "pedroza",
  "napa",
  "graph",
  "rest",
  "api"
 ],
 "facts": {
  "contract_json": "https://miscsubjects.com/graph/pedroza.json",
  "contract_text": "https://miscsubjects.com/graph/pedroza.txt?view=contract",
  "durable_copy": "https://github.com/massoumicyrus/pedroza-open-graph",
  "all_calls_with_replies": "https://github.com/massoumicyrus/pedroza-open-graph/blob/main/CONTRACTS.md",
  "read_key_needed": false,
  "write_key_needed": true
 },
 "card_fields": [
  "contract_json",
  "durable_copy"
 ],
 "body": [
  "The graph answers plain HTTP calls. Reading needs no account and no key. Changing it needs the owner key and the hash of the version you read.",
  "## Start here\n\n`GET https://miscsubjects.com/graph/pedroza.json` returns a JSON document that lists every operation, its method, path and body, and the vocabulary of types and relations.",
  {
   "type": "json",
   "ref": "#facts",
   "title": "Where everything is"
  },
  "## Every call\n\nEach call, from the simplest file read to publishing an article, is listed with its exact request and the reply it returned in [CONTRACTS.md](https://github.com/massoumicyrus/pedroza-open-graph/blob/main/CONTRACTS.md). Calls are grouped in six levels; levels 1–4 need no key."
 ],
 "sources": [
  {
   "id": "s1",
   "url": "https://raw.githubusercontent.com/massoumicyrus/pedroza-open-graph/main/GUIDE.md",
   "title": "Pedroza open graph: guide",
   "publisher": "GitHub: massoumicyrus/pedroza-open-graph",
   "source_type": "dataset",
   "quote": "You don't need an account or a password.",
   "quote_sha256": "23ae6395380d45bd4ff6184f9ee9f030fe457e0ff2d4a3500d65053a46526802",
   "http_status": 200,
   "snapshot_sha256": "6f79973eb09bacd368e9cc3e5084a92611288c5d8f66e328a3a104755d160620",
   "snapshot_bytes": 7796,
   "quote_found": true,
   "verified_at": "2026-12-03T04:05:39.358Z"
  }
 ],
 "type": "article",
 "created": "2026-12-03T04:05:36.977Z",
 "updated": "2026-12-03T04:05:40.370Z",
 "version": 4,
 "published_at": "2026-12-03T04:05:40.370Z",
 "hash": "b9968c58b257748c30d29283151865b123e5d6547cd484a4798e3edec01127b4",
 "theme"
… (6490 more characters; the full reply is in the file linked in this row)
```

<a id="call-41"></a>
### 41. Anyone reads the published page

**Returns:** HTML page.

**Writes:** nothing

**Contract** (as written; `{{…}}` explained above):

```json
{
 "method": "GET",
 "url": "https://miscsubjects.com/a/pedroza-graph-rest-contracts",
 "headers": {},
 "body": null
}
```

**curl** (values as sent in the live run):

```bash
curl -sS -X GET https://miscsubjects.com/a/pedroza-graph-rest-contracts
```

**Live reply:** HTTP 200, 426 ms, 129179 bytes, text/html; charset=utf-8, run 2026-12-03T04:05:41+00:00. Expected 200: yes. [Full reply](contracts/replies/41.txt)

```
<!doctype html><html lang="en" data-article-page><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="light dark">
<title>The Pedroza graph over REST: every call, with its reply</title><link rel="canonical" href="https://miscsubjects.com/a/pedroza-graph-rest-contracts"><meta name="description" content="How to read, search, walk and change the Pedroza / Napa graph with plain HTTP calls, from a browser, curl or a Google Sheet. No programming needed."><meta property="og:description" content="How to read, search, walk and change the Pedroza / Napa graph with plain HTTP calls, from a browser, curl or a Google Sheet. No programming needed.">
<meta property="og:title" content="The Pedroza graph over REST: every call, with its reply"><meta property="og:type" content="article"><meta property="og:image" content="https://miscsubjects.com/brand/og.png"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="any"><link rel="icon" href="/brand/favicon.svg" type="image/svg+xml">
<link rel="alternate" type="application/json" href="/a/pedroza-graph-rest-contracts.json"><link rel="alternate" type="text/markdown" href="/a/pedroza-graph-rest-contracts.md">
<link rel="stylesheet" href="/site/v3/chrome.css"><style>:root{--color-page-bg:#f5f5f7;--color-sheet-bg:#ffffff;--color-ink:#1d1d1f;--color-soft:#424245;--color-muted:#6e6e73;--color-dim:#86868b;--color-line:#d2d2d7;--color-accent:#0071e3;--color-accent-soft:rgba(0,113,227,0.08);--color-link:#0066cc;--color-selection:rgba(0,113,227,0.18);--color-widget-bg:#f5f5f7;--color-widget-border:#d2d2d7;--color-card-bg:#ffffff;--color-code-bg:#f5f5f7;--color-json-bg:#161b19;--color-json-ink:#e6e1d4;--color-json-key:#7fd3c3;--color-json-string:#e9c46a;--color-json-number:#f4a261;--color-json-bool:#c792ea;--color-json-null:#928d7e;--color-json-punct:#6b6759;--color-json-bar:#0e1512;--color-kind-badge-bg:#0e6e60;--color-kind-badge-ink:#ffffff;--font-display:-apple-system,BlinkMacSystemFont,"SF Pro Display","SF Pro Text","Helvetica Neue",Helvetica,Arial,sans-serif;--font-body:-apple-system,BlinkMacSystemFont,"SF Pro Display","SF Pro Text","Helvetica Neue",Helvetica,Arial,sans-serif;--font-mono:ui-monospace,SFMono-Regular,"SF Mono",Menlo,Consolas,monospace;--size-body:17px;--size-small:17px;--size-eye:17px;--size-lead:17px;--size-h1:52px;--size-h2:34px;--size-h3:22px;--size-byline:17px;--size-h1-measure:none;--size-code
… (126643 more characters; the full reply is in the file linked in this row)
```

<a id="call-42"></a>
### 42. Create a throwaway draft (for the delete call)

**Returns:** JSON, status 201.

**Writes:** creates draft rest-contract-delete-demo-2026-12-02

**Contract** (as written; `{{…}}` explained above):

```json
{
 "method": "POST",
 "url": "https://miscsubjects.com/api/jarticles",
 "headers": {
  "x-terminal-key": "{{KEY}}",
  "content-type": "application/json"
 },
 "body": {
  "slug": "rest-contract-delete-demo-2026-12-02",
  "title": "Delete demonstration",
  "kind": "note",
  "status": "draft",
  "summary": "Created only to show the delete call.",
  "body": "Created only to show the delete call."
 }
}
```

**curl** (values as sent in the live run):

```bash
curl -sS -X POST -H "x-terminal-key: $MISC_KEY" -H 'content-type: application/json' --data-binary '{"slug": "rest-contract-delete-demo-2026-12-02", "title": "Delete demonstration", "kind": "note", "status": "draft", "summary": "Created only to show the delete call.", "body": "Created only to show the delete call."}' https://miscsubjects.com/api/jarticles
```

**Live reply:** HTTP 201, 614 ms, 321 bytes, application/json; charset=utf-8, run 2026-12-03T04:05:41+00:00. Expected 201: yes. [Full reply](contracts/replies/42.txt)

```
{
 "added": "rest-contract-delete-demo-2026-12-02",
 "hash": "9a6031fc35fdb01d75f697882d04c46500b97f09cb0180575e8827086c69a09b",
 "version": 1,
 "page": "https://miscsubjects.com/a/rest-contract-delete-demo-2026-12-02",
 "json": "https://miscsubjects.com/a/rest-contract-delete-demo-2026-12-02.json",
 "links": []
}
```

<a id="call-43"></a>
### 43. Read its hash

**Returns:** JSON with hash.

**Writes:** nothing

**Contract** (as written; `{{…}}` explained above):

```json
{
 "method": "GET",
 "url": "https://miscsubjects.com/api/jarticles/rest-contract-delete-demo-2026-12-02",
 "headers": {
  "x-terminal-key": "{{KEY}}"
 },
 "body": null
}
```

**curl** (values as sent in the live run):

```bash
curl -sS -X GET -H "x-terminal-key: $MISC_KEY" https://miscsubjects.com/api/jarticles/rest-contract-delete-demo-2026-12-02
```

**Live reply:** HTTP 200, 314 ms, 3834 bytes, application/json; charset=utf-8, run 2026-12-03T04:05:42+00:00. Expected 200: yes. [Full reply](contracts/replies/43.txt)

```
{
 "record": {
  "schema": "jarticle/1",
  "status": "draft",
  "slug": "rest-contract-delete-demo-2026-12-02",
  "title": "Delete demonstration",
  "kind": "note",
  "summary": "Created only to show the delete call.",
  "body": "Created only to show the delete call.",
  "type": "article",
  "created": "2026-12-03T04:05:41.857Z",
  "updated": "2026-12-03T04:05:41.857Z",
  "version": 1,
  "hash": "9a6031fc35fdb01d75f697882d04c46500b97f09cb0180575e8827086c69a09b"
 },
 "hash": "9a6031fc35fdb01d75f697882d04c46500b97f09cb0180575e8827086c69a09b",
 "validation": {
  "ok": true,
  "errors": []
 },
 "links": [],
 "page": "https://miscsubjects.com/a/rest-contract-delete-demo-2026-12-02",
 "calls": [
  {
   "what": "this article as a page (no key)",
   "method": "GET",
   "url": "https://miscsubjects.com/a/rest-contract-delete-demo-2026-12-02",
   "headers": {}
  },
  {
   "what": "this article as its object (no key)",
   "method": "GET",
   "url": "https://miscsubjects.com/a/rest-contract-delete-demo-2026-12-02.json",
   "headers": {}
  },
  {
   "what": "this article as Markdown (no key)",
   "method": "GET",
   "url": "https://miscsubjects.com/a/rest-contract-delete-demo-2026-12-02.md",
   "headers": {}
  },
  {
   "what": "the object with its hash, drafts too",
   "method": "GET",
   "url": "https://miscsubjects.com/api/jarticles/rest-contract-delete-demo-2026-12-02",
   "headers": {
    "x-terminal-key": "<YOUR_TERMINAL_KEY>"
   }
  },
  {
   "what": "one piece and that piece’s hash",
   "method": "GET",
   "url": "https://miscsubjects.com/api/jarticles/rest-contract-delete-demo-2026-12-02/at?path=facts",
   "headers": {
    "x-terminal-key": "<YOUR_TERMINAL_KEY>"
   }
  },
  {
   "what": "grep: every key or value that matches, with the path to change it",
   "method": "GET",
   "url": "https://miscsubjects.com/api/jarticles/rest-contract-delete-demo-2026-12-02/grep?q=owner",
   "headers": {
    "x-terminal-key": "<YOUR_TERMINAL_KEY>"
   }
  },
  {
   "what": "change pieces (set, merge, delete, append, insert, move); if-match is the hash",
   "method": "PATCH",
   "url": "https://miscsubjects.com/api/jarticles/rest-contract-delete-demo-2026-12-02",
   "headers": {
    "x-terminal-key": "<YOUR_TERMINAL_KEY>",
    "content-type": "application/json",
    "if-match": "<hash from the read>"
   },
   "body": {
    "ops": [
     {
      "op": "set",
      "path": "facts.example",
      "value": 1
     }
    ]
   }
  },
  {
   "what": "replace the whole object",
   "met
… (987 more characters; the full reply is in the file linked in this row)
```

<a id="call-44"></a>
### 44. Delete an article

**Returns:** JSON {deleted, last}: the article is gone; last is its final content.

**Writes:** deletes draft rest-contract-delete-demo-2026-12-02

**Contract** (as written; `{{…}}` explained above):

```json
{
 "method": "DELETE",
 "url": "https://miscsubjects.com/api/jarticles/rest-contract-delete-demo-2026-12-02",
 "headers": {
  "x-terminal-key": "{{KEY}}",
  "if-match": "{{row:43.hash}}"
 },
 "body": null
}
```

**curl** (values as sent in the live run):

```bash
curl -sS -X DELETE -H "x-terminal-key: $MISC_KEY" -H 'if-match: 9a6031fc35fdb01d75f697882d04c46500b97f09cb0180575e8827086c69a09b' https://miscsubjects.com/api/jarticles/rest-contract-delete-demo-2026-12-02
```

**Live reply:** HTTP 200, 622 ms, 547 bytes, application/json; charset=utf-8, run 2026-12-03T04:05:42+00:00. Expected 200: yes. [Full reply](contracts/replies/44.txt)

```
{
 "deleted": "rest-contract-delete-demo-2026-12-02",
 "last": {
  "schema": "jarticle/1",
  "status": "draft",
  "slug": "rest-contract-delete-demo-2026-12-02",
  "title": "Delete demonstration",
  "kind": "note",
  "summary": "Created only to show the delete call.",
  "body": "Created only to show the delete call.",
  "type": "article",
  "created": "2026-12-03T04:05:41.857Z",
  "updated": "2026-12-03T04:05:41.857Z",
  "version": 1,
  "hash": "9a6031fc35fdb01d75f697882d04c46500b97f09cb0180575e8827086c69a09b"
 }
}
```

## Run it from a Google Sheet, no code

1. Paste [contracts/sheet.html](contracts/sheet.html) (open it in a browser, select all, copy) into an empty Google Sheet, or import [contracts/sheet.tsv](contracts/sheet.tsv).
2. Extensions > Apps Script: paste [contracts/sheet.gs](contracts/sheet.gs), save, reload the sheet. A **Contracts** menu appears.
3. Select a row, Contracts > Run selected row: column B is replaced by the new reply. Writes (levels 5-6) need Contracts > Set owner key first.
4. To make a new call, add a row: column A = {"method","url","headers","body"}, column C = a new number.

## Run it again from a terminal

```bash
python3 tools/run_contracts.py            # every call; reads the owner key from ~/.misc-sheets-key
python3 tools/run_contracts.py --only 1-20 # the no-key calls only
python3 tools/contracts_out.py            # rewrite this file and the sheet files
```
