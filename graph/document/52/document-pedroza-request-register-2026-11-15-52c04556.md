# Pedroza requests, statuses, returns and object graph explanation

`document:pedroza-request-register-2026-11-15` · type `document` · [JSON](document-pedroza-request-register-2026-11-15-52c04556.json)

## Record

- **id**: document:pedroza-request-register-2026-11-15
- **type**: document
- **title**: Pedroza requests, statuses, returns and object graph explanation
- **text**: 

```
Use graph:'pedroza' inside the JSON selector passed to GET /graph/query.json?q={URL-encoded JSON} or POST /api/jarticles/query. Query pages and walk pages accept limit1–200; use returned pagination rather than raising that limit. Walks use POST /api/graph/walk (or GET /graph/walk.json), depth0–20 per call, and direction in/out/both. Walk exploration is capped at10,000 discovered nodes; inspect truncation and expand a returned canonical node to continue. Query selector nesting is limited to20; query sort direction is asc/desc. Repeated canvas expansion does not mean an unbounded single request. Exact query example: https://miscsubjects.com/graph/query.json?q=%7B%22graph%22%3A%22pedroza%22%2C%22id%22%3A%22document%3Anapa-countywide-coverage-matrix-20261116%22%2C%22limit%22%3A1%7D
```

- **acquisition_rules**: 

```json
{
 "adversarial_verification": "Test omissions, narrowing, contradictions and withholding grounds against the requested scope and original evidence; do not presume dishonesty or misconduct.",
 "comparisons": "Use supported lifecycle dates and comparable cohorts; report missingness, censoring, sample sizes and uncertainty. Officeholding alone is not participation. Relationship overlap is not a corruption finding.",
 "deadline": "The nine November16,2026 submission receipts retain calculated_deadline:null and no agency-confirmed determination deadline. Receipt plus ten calendar days gives the nominal arithmetic date November26,2026. The County and City identify Thanksgiving and the following Friday as office closures; November30,2026 is derived next-open-office follow-up scheduling guidance, not an agency-confirmed deadline or a final legal determination of the due date. Preserve the receipt/counting basis and any actual determination or unusual-circumstances extension separately. No extension or production date is assumed. The reported business-day amendment effective January1,2027 is not applied to these November2026 receipts. Sources: https://www.boe.ca.gov/proptaxes/pdf/325_0015.pdf ; https://post.ca.gov/portals/0/post_docs/publications/Records_Management.pdf ; https://www.cityofnapa.org/DocumentCenter/View/15073/2026-City-Council-and-Holiday-Calendar ; https://www.napacounty.gov/m/directory/department?did=175 .",
 "parcel_requests": "Use accessible indexes and source-identified instrument numbers. Recorder26-1536/1594 said no title research and document numbers required for copying quotes. Assessor26-1607 authorization form is not building-record production; distinguish restricted building details from public planning/recorded documents.",
 "source_identity": "Source observations from different systems are distinct records. Do not equate their counts with unique decisions or merge underlying entities on names alone.",
 "submissions": "Three gap supplements have agency receipts: County26-1625, City26-663 and County26-1626. Five identified drafts remain unsent. Nine later receipt-backed filings are in the285-request tracker. Receipts do not establish substantive production; further submissions and fees require authorization."
}
```

- **coverage**: 

```json
{
 "agency_requests": 285,
 "coverage_categories": 48,
 "distinct_linked_return_ids": 75,
 "exclusions": [
  "Unobtained original files and material agency productions",
  "Unresolved identities and historical source-ID references",
  "Not a verified census of every governmental decision or every private economic beneficiary",
  "Independent jurisdiction and comparison-population coverage gaps remain open"
 ],
 "observed_at": "2026-11-16T13:23:08.554646+00:00",
 "owner_instruction_objects": 9,
 "production_complete": false,
 "scope": "Reconciled Pedroza/Murray, Dodd and current Napa acquisition objects; currently obtained decision-source inventories are separately itemized.",
 "submitted_gap_supplements": 3,
 "unsent_supplements": 5
}
```

- **created_at**: 2026-11-16T08:06:06.078Z
- **delivery_id**: document:napa-investigation-delivery-20261116
- **explanation**: 

```json
{
 "agency_status": "submission_state records the evidence for filing. latest_observed_state is an attributed state, with dated correspondence and source evidence. A sent message, agency receipt, acknowledgment, closure and production are different events. A later reply need not erase an earlier production.",
 "definition": "An object graph is a set of independently addressable typed objects joined by directed, evidence-bearing relationships. JSON is its interchange format; the canvas is a view of the same objects.",
 "facts": "A fact is an addressable sourced assertion. Source wording, observation dates, uncertainty, corrections and the source's own statements remain distinguishable. Retrieved source text is not automatically a verified fact.",
 "identity": "A canonical ID names one object. Repeated appearances are references to that ID. A person, their role, their winery, a source document and an observation about that document remain distinct. Shared names are not identity evidence.",
 "ontologies": "Ontology membership and source-specific types coexist. Query type/kind, fields, words, related selectors and classified_as relationships. An ontology is a classification of shared objects, not a second copy of them.",
 "owner_status": "Owner tasks contain the literal instruction, state, delivery_status, acceptance_results, result_ids and evidence. A task may be implemented for the available corpus while inaccessible original data remains an explicitly open requirement. Historical source-reported completion is not a newly verified completion.",
 "privacy": "Public queries exclude private objects and private binary containers. Owner-authorized reads resolve their existing IDs. Access credentials never belong in an object, public link or query.",
 "relationships": "Each relationship has from, relation and to, plus evidence or provenance. Traversing an incoming relationship provides the reciprocal view without manufacturing an inverse fact.",
 "requests": "Agency requests use public_records_request. Owner instructions use the existing task type with request_class=owner_instruction. Both retain their wording or wording references, status evidence and result references. Proposed acquisitions, unfiled drafts and historical tasks retain their original types and states.",
 "returns": "Request-to-document relationships use document_released_for_request; correspondence-to-request uses correspondence_for_request. The document has its own ID, retrieval state, byte count, hash and source/container references. A release announcement alone never proves that file bytes were retrieved or that every requested record was produced.",
 "self_explanation": "Read this contract, then the graph root and document:pedroza-request-register-2026-11-15. Follow owner instruction tasks to their results, verification receipts and remaining source requirements. Read revision and live_revision before paginating.",
 "traversal": "Start with any canonical ID. Read or walk in, out or both; expand any returned ID. Each call supports depth 0–20 and pagination. The canvas can continue expanding; this does not promise an infinite response, unlimited capacity or a complete graph of the world."
}
```

- **latest_dataset**: 79b777762b940467d16de8bd4c78e590a9f57bb304abc6baacfdd3a796deb54d
- **owner_request_ids**: 

```json
[
 "task:pedroza-owner-request:graph",
 "task:pedroza-owner-request:plain-and-reconciliation",
 "task:pedroza-owner-request:requests",
 "task:pedroza-owner-request:self-explanation",
 "task:napa-countywide-records-acquisition-2026-11-16",
 "task:pedroza-gregory-discretionary-comparison",
 "task:build-google-storage-cutover-20261116",
 "task:owner-request-napa-county-city-supplements-20261116",
 "task:owner-request-napa-personal-records-and-system-discovery-20261116"
]
```

- **provenance**: 

```json
[
 {
  "source_id": "pedroza-graph"
 },
 {
  "locator": "Four owner work requests and explicit graph approval",
  "source_id": "owner:current-chat"
 }
]
```

- **queries**: 

```json
{
 "all_requests": {
  "graph": "pedroza",
  "limit": 200,
  "type": "public_records_request"
 },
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
 "evidenced_submissions": {
  "graph": "pedroza",
  "limit": 200,
  "type": "public_records_request",
  "where": {
   "submission_state": {
    "in": [
     "agency_receipt_verified",
     "sent_message_verified",
     "agency_response_observed"
    ]
   }
  }
 },
 "exact_object": {
  "graph": "pedroza",
  "id": "source_observation:napa-bos:2020-03-24:6G",
  "limit": 1
 },
 "guide": {
  "id": "document:pedroza-request-register-2026-11-15"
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
 "owner_results": {
  "depth": 1,
  "direction": "both",
  "id": "task:pedroza-owner-request:requests",
  "include_evidence": true,
  "limit": 200
 },
 "request_history": {
  "depth": 2,
  "direction": "both",
  "id": "request:napa-county:26-1578",
  "include_evidence": true,
  "limit": 200
 },
 "requests": {
  "graph": "pedroza",
  "limit": 200,
  "type": "public_records_request"
 },
 "responses": {
  "graph": "pedroza",
  "limit": 200,
  "related": {
   "predicate": "correspondence_for_request",
   "to": "request:napa-county:26-1578"
  }
 },
 "returns": {
  "graph": "pedroza",
  "limit": 200,
  "related": {
   "from": "request:napa-county:26-1578",
   "predicate": "document_released_for_request"
  }
 },
 "status_filter_example": {
  "graph": "pedroza",
  "limit": 200,
  "type": "public_records_request",
  "where": {
   "latest_observed_state": {
    "contains": "clarification"
   }
  }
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
}
```

- **references**: 

```json
{
 "comparison": "document:pedroza-gregory-comparison-contract-20261116",
 "coverage": "document:napa-countywide-coverage-matrix-20261116",
 "data_quality": "document:pedroza-gregory-comparison-data-quality-20261116",
 "delivery": "document:napa-investigation-delivery-20261116",
 "fact_reconciliation": "document:pedroza-reconciliation-2026-11-15",
 "historical_inventory": "document:napa-agendanet-inventory-2026-11-16",
 "modern_inventories": [
  "document:napa-legistar-inventory-2026-11-16",
  "document:napacity-legistar-inventory-2026-11-16"
 ],
 "supplements": "document:napa-countywide-unsent-gap-supplements-20261116",
 "tracker": "document:napa-countywide-production-tracker-20261116"
}
```

- **relations**: 

```json
[
 {
  "evidence": "owner:current-chat",
  "relation": "about",
  "to": "pedroza-graph"
 }
]
```

- **usage_documentation**: 

```json
{
 "authentication": {
  "read": "Public projection excludes private objects; owner-authorized reads can resolve their existing IDs.",
  "unavailable_object": "404 for unavailable/private objects in a public read.",
  "write": "Existing owner session or X-Terminal-Key header. Credentials remain outside objects, URLs and logs."
 },
 "comparison": "The available comparison result is explicitly not_estimable with null estimate/approval duration where appropriate. Querying stored intervals or relationship records is not a completed countywide comparison population or a statistical preferential-treatment engine.",
 "execution_limits": {
  "concurrency": "The current runtime allows two active graph operations. A plaintext stream holds its slot until completion/cancellation. Busy operations return HTTP 503 with an error; use bounded backoff and avoid parallel retries. Do not retry an ambiguous mutation until persisted state is reconciled.",
  "query_limit": {
   "default": 50,
   "maximum": 200,
   "minimum": 1
  },
  "selectors": {
   "nested_depth_max": 20,
   "offset": "Nonnegative integer",
   "query_sort": "Lexicographic comparison of stringified values from index entries or full live objects. Imported nested fields absent from entry metadata are not hydrated for sorting and therefore do not supply the intended field value; use an available indexed field such as id, name or date."
  },
  "walk": {
   "default_depth": 1,
   "default_page_limit": 50,
   "depth_max": 20,
   "depth_min": 0,
   "explored_nodes_max": 10000,
   "note": "A page can include additional path ancestors; returned counts selected related objects. Expand a returned canonical ID to continue beyond one exploration.",
   "page_limit_max": 200,
   "page_limit_min": 1
  }
 },
 "identity_qualifications": {
  "aliases": "canonical_id requires a distinct existing visible canonical target plus identity_evidence. Name matches alone do not establish identity.",
  "contact": "The mutation route trims the supplied value for ID comparison; it does not itself promise email case normalization or E.164 phone conversion. Preserve the existing canonical identity convention and source evidence.",
  "fact": "fact: plus first 16 lowercase SHA256 hex characters of exact src + exact quote; route enforces the applicable fact identity rules.",
  "role": "role:<person>~<organization>~<title slug> is the advertised client convention. The mutation route requires person, organization, title/function and src, but does not derive/validate that full role ID."
 },
 "operations": {
  "add": {
   "body": "Existing canonical id, existing type, fields and optional relations:[{relation,to,evidence}]. Non-task factual objects require src, source or provenance; new tasks require title/spec/state:'open'. Default visibility is private.",
   "duplicate": "409 if ID already exists, including retained tombstones.",
   "identities": "Facts and contacts have additional ID/field checks. Do not invent identity merges or new ontology conventions.",
   "method": "POST",
   "path": "/api/graph/objects",
   "response": {
    "body": {
     "object": "Created object",
     "ok": true,
     "revision": "New live revision"
    },
    "status": 201
   }
  },
  "article": {
   "create": "Use add with type:'article', title, body, sources, existing widgets and provenance.",
   "method": "GET",
   "path": "/graph/article?id={encoded article ID}",
   "response": "Existing article HTML renderer, or redirect to its existing canonical article URL.",
   "rules": "Source widgets retain source-specific renderers. Article references and graph_query widgets use canonical IDs/selectors; they do not clone related entities."
  },
  "canvas": {
   "limit": "The canvas searches the first30 results; its displayed match count can exceed the number of search buttons and it has no search-results pagination control. More connections paginates only the latest graph expansion by posting its returned next query. Expansions accumulate canonical objects and edge IDs; Copy JSON copies that accumulated canvas state, not the entire graph. A view change clears the accumulated canvas and reloads the current root. The canvas walks both directions by default and its SVG lines have no arrowheads; use JSON from/to and root-relative relationship.direction to determine direction. 'JSON copied' confirms clipboard.writeText resolved; exact clipboard readback is a separate focused-page/permission test. This is an expandable view of the same finite graph, not an unlimited response. HTML reachability alone is not browser-interaction verification.",
   "method": "GET",
   "path": "/graph/canvas?root={encoded canonical ID}",
   "response": "HTML entry point with graph reads, search limited to the first30 results, expansion, connection pagination, view selection, JSON copy, zoom and pan controls."
  },
  "contract": {
   "method": "GET",
   "path": "/graph/pedroza.json",
   "response": "Live execution contract, base counts, visible live counts, source coverage and revision identifiers."
  },
  "edit": {
   "body": {
    "reason": "Reason for correction",
    "relations": [
     {
      "evidence": "Evidence ID or source reference",
      "relation": "about",
      "to": "Existing object ID"
     }
    ],
    "set": {
     "field.path": "Source-supported updated value"
    }
   },
   "headers": {
    "If-Match": "Current object.hash"
   },
   "method": "PATCH",
   "path": "/api/graph/objects/{encoded ID}",
   "response": {
    "object": "Updated object",
    "ok": true,
    "revision": "New live revision"
   },
   "rules": "id/type/hash/json/page/history are not directly editable. Recheck current state after 412. Relation writes require an existing visible target, a predicate and evidence; one from/relation/to triple retains one edge ID. Empty relations changes no edges."
  },
  "import": {
   "authentication": "Owner authentication; same existing authorized header/session.",
   "errors": {
    "conditional_storage_conflict": 412,
    "dataset_mismatch_for_verify": 409,
    "invalid_payload_or_missing_partition": 400,
    "non_post": 405,
    "unauthorized": 401
   },
   "method": "POST",
   "note": "The current unknown-op error mentions only part/commit even though verify is implemented.",
   "operations": {
    "commit": {
     "body": {
      "head": "Complete existing-format head referencing staged index, edge and object partitions",
      "op": "commit"
     },
     "caller_requirements": "The route does not validate a caller expected prior dataset, additive preservation, recursive partition references, all IDs, all edge endpoints or source fidelity. Those checks must be performed by the authorized importer before committing.",
     "response": {
      "head": "Supplied committed head",
      "ok": true
     },
     "semantics": "Checks direct head.index, head.edges and head.parts objects exist, writes the head using its latest-read storage etag, then clears graph caches."
    },
    "part": {
     "body": {
      "hash": "Optional expected digest",
      "op": "part",
      "value": "Existing partition payload"
     },
     "response": {
      "hash": "SHA256 digest",
      "ok": true
     },
     "semantics": "Digest hashes a string directly, otherwise JSON.stringify(value). Rejects supplied hash mismatch; stores the content-addressed partition only when absent."
    },
    "verify": {
     "body": {
      "dataset": "Current dataset ID",
      "op": "verify",
      "verification": "Actual verification receipt"
     },
     "response": {
      "ok": true,
      "verification": "Supplied receipt"
     },
     "semantics": "Requires dataset to equal current head dataset (409 otherwise), then persists the supplied verification. It does not execute tests."
    }
   },
   "path": "/api/graph/import",
   "scope": "Existing owner-only operator REST route, distinct from ordinary object additions. Documentation does not authorize architecture, mapping or identity changes."
  },
  "mcp": {
   "args": {
    "graph": "pedroza",
    "op": "contract|query|object|walk|mutate"
   },
   "limits": "Same visibility and conditional-write rules. This graph-specific tool does not advertise op:'schema' or op:'import'.",
   "mutate": "Supply method, id where applicable, hash for conditional writes, and object containing the existing REST mutation body. Put relations in object when needed.",
   "query": "Pass the graph query selector with op:'query'; op:'object' and op:'walk' use the neighborhood operation.",
   "response": "Existing GRAPH result with ok plus operation fields, or ok:false/error/status.",
   "tool": "GRAPH"
  },
  "plain_text": {
   "default_view": "all",
   "method": "GET",
   "path": "/graph/pedroza.txt?view={all|contract|facts|reconciliation|requests|owner_requests}",
   "privacy": "Authenticated and anonymous streams have different visibility. Access scopes and snapshot revisions must accompany byte counts/hashes.",
   "response": "text/plain UTF-8 stream. Contract is printed once; the root's repeated injected execution_contract is represented by a reference.",
   "snapshot": "Dataset and live revision are fixed at stream start. Read through the final EXPORT COMPLETE marker; disconnects, partial bodies and missing markers do not establish complete export.",
   "test_bounds": "Any verifier byte/time cutoff is a client test bound, not an advertised server export-size guarantee.",
   "views": "all covers all visible canonical objects and relationships; requests includes request records, dated correspondence and linked returns; owner_requests includes owner-instruction tasks, request register and approval record."
  },
  "public_search": {
   "method": "GET",
   "path": "/graph/query.json?q={URL-encoded JSON selector}",
   "response": "Same graph query envelope when graph:'pedroza' is supplied.",
   "selector": {
    "graph": "pedroza",
    "limit": 200,
    "q": "source_observation:agendanet:BOS:item:"
   }
  },
  "read": {
   "method": "GET",
   "path": "/graph/object.json?id={encoded canonical ID}&depth=1",
   "response": "Neighborhood envelope with root, object, objects keyed by canonical ID, relationships, distances, pagination, revisions and coverage. Alias requests resolve to canonical IDs."
  },
  "read_current": {
   "method": "GET",
   "path": "/api/graph/objects/{encoded ID}",
   "purpose": "Read this hash immediately before conditional edits, deletion or task transitions.",
   "response": {
    "object": "Current canonical object including hash, json, page and alias metadata"
   }
  },
  "remove": {
   "effect": "Tombstones the projection object while retaining prior source/revision evidence. This contract does not advertise a restore operation.",
   "headers": {
    "If-Match": "Current object.hash"
   },
   "method": "DELETE",
   "path": "/api/graph/objects/{encoded ID}",
   "response": {
    "deleted": true,
    "id": "Canonical ID",
    "ok": true,
    "revision": "New live revision"
   }
  },
  "search": {
   "body": {
    "graph": "pedroza",
    "id": "source_observation:napa-bos:2020-03-24:6G",
    "limit": 1
   },
   "method": "POST",
   "path": "/api/jarticles/query",
   "response": {
    "coverage": "Source coverage",
    "graph": "pedroza",
    "items": "Canonical objects or requested selections",
    "live_revision": "Live additions/corrections revision",
    "next": "Next selector or null",
    "returned": "Page count",
    "revision": "Imported dataset",
    "total": "Number matching"
   }
  },
  "task": {
   "body": {
    "action": "take|release|complete|reopen",
    "evidence": [
     "Existing evidence ID or source URL"
    ],
    "worker": "Worker ID"
   },
   "create": "Use add with type:'task', title, full spec and state:'open'. Historical/native task types keep their existing APIs and meanings.",
   "errors": {
    "invalid_transition_or_non_task": 409,
    "stale_hash": 412
   },
   "evidence_validation": "The route requires a nonempty evidence array for complete; it does not resolve every reference or substantively validate the evidence. The caller must attach actual results and verify them.",
   "headers": {
    "If-Match": "Current object.hash"
   },
   "method": "POST",
   "path": "/api/graph/tasks/{encoded ID}",
   "response": {
    "object": "Task with updated state/history",
    "ok": true,
    "revision": "New live revision"
   },
   "transitions": {
    "complete": "taken → done",
    "release": "taken → open",
    "reopen": "done → open",
    "take": "open → taken"
   }
  },
  "walk": {
   "body": {
    "depth": 1,
    "direction": "both",
    "id": "person-ryan-gregory",
    "include_evidence": true,
    "limit": 200,
    "offset": 0,
    "predicates": [
     "recused_from"
    ]
   },
   "filters": "include filters result types/views after traversal. predicates limits traversed relationships. include_evidence:true includes structural/source/mention/membership relationships excluded by default. The winery include view is a name/text heuristic, not an authoritative winery classification or current licensing determination.",
   "method": "POST",
   "path": "/api/graph/walk",
   "response": "Neighborhood envelope; shared edge IDs remain the same in incoming and outgoing traversal."
  }
 },
 "query_semantics": {
  "example_note": "The numeric field example describes selector syntax only; it does not assert that this field or a complete duration population exists.",
  "explicit_graph": "For Pedroza-only POST /api/jarticles/query or GET /graph/query.json, supply graph:'pedroza' (scope:'pedroza' also dispatches there).",
  "numeric": "Numeric operators use Number(value). Add exists:true to exclude missing/null values, and use appropriate numeric source fields. A null value is not an observed zero.",
  "numeric_example": {
   "graph": "pedroza",
   "kind": "source_observation",
   "limit": 200,
   "where": {
    "application_duration_days": {
     "exists": true,
     "gt": 0
    }
   }
  },
  "pagination": "Pass returned next verbatim. The graph query reports revision and live_revision; if either changes between pages, restart. It does not enforce a caller snapshot token automatically.",
  "related": "Exactly one of from or to, with an exact predicate. The endpoint may be an ID or nested selector. Array means all; all/any combine selectors. The existing donor_owned_wineries example returns businesses owned by objects linked through recorded donations to a committee supporting Pedroza. It does not itself establish winery classification. Treat these results as candidate donor-owned businesses, preserve canonical IDs, and inspect ownership, contribution and source evidence. Adding where:{source_entity_type:{contains:'winery'}} restricts results to the existing source-reported winery labels; this subset is incomplete and is not current licensing verification. The retained Hall ownership example uses company-hall-wines, whose source_entity_type is 'company / business (legal form as sourced)'; company-hall-wines-hall-wines-llc has the separate label 'company / winery brand'. Do not merge those IDs or silently substitute one for the other. The current Hall owns edge cites fact:hall-wines:ownership:official, resolving to canonical fact:82a4ab559bc90922, marked verified_primary_source and observed 2026-11-15T00:41:59.570Z. Its official source https://hallwines.com/pages/hall-wines-palm-springs-visit-faq identifies Craig and Kathryn Hall as HALL's owners. The statement remained present on 2026-11-16; the page displays an update date of 2026-10-30. Historical WAR ROOM row E021 remains preserved as earlier evidence. In the observed queries, the source_entity_type winery-filtered subset returned 0 matches while the general donor-owned business query returned Hall; the label-filtered subset remains incomplete.",
  "scope_all": "The outer unified query wrapper supports scope:'all' across existing providers including Pedroza. Use explicit graph:'pedroza' for graph-specific censuses and revision checks.",
  "sort": "Sorting uses index-entry fields for imported objects and full fields for live objects. A where filter can hydrate an imported field that sort still cannot access. Use an available indexed field; arbitrary imported nested-field sorting is not established.",
  "strings": "Equality and contains/has use case-insensitive string comparisons; contains/has mean substring matching. Arrays match an element.",
  "where_operators": [
   "eq",
   "is",
   "contains",
   "has",
   "not",
   "in",
   "exists",
   "gt",
   "gte",
   "lt",
   "lte"
  ]
 },
 "scope": "Supported graph operations over retained records. Describes existing routes and limitations; does not promise every conceivable operation, complete government records, or completed statistical comparisons.",
 "verification": "Describe registered, callable, executed, passed and incomplete separately. Source index census completeness is limited to the published source ranges; it does not establish all actual decisions or complete underlying files."
}
```

- **usage_documentation_source**: 

```json
{
 "review_scope": "Reviewed documentation of14existing graph operations plus the existing owner-only import route; no runtime/schema/type change and no claim that every operation was tested.",
 "sha256": "4a604e0b11082b62c2cfcbf255a0587f8c1f2c8d7087b29b6b5c42227674a939"
}
```

- **verification_ref**: document:pedroza-request-verification-2026-11-16
- **verified_at**: 2026-11-16T09:00:01.795Z
- **visibility**: public

## Links out (this → other)

**about** (16)

- [Napa historical AgendaNet inventory —28 published collections](../f4/document-napa-agendanet-inventory-2026-11-16-f4e80f27.md) `document:napa-agendanet-inventory-2026-11-16`
- [Napa countywide records acquisition:48-category coverage matrix](../17/document-napa-countywide-coverage-matrix-20261116-17ad103b.md) `document:napa-countywide-coverage-matrix-20261116`
- [Napa precise residual acquisition supplements — submitted and unsent](../2d/document-napa-countywide-unsent-gap-supplements-20261116-2db70721.md) `document:napa-countywide-unsent-gap-supplements-20261116`
- [Napa investigation — complete delivery register and remaining evidence requirements](../bc/document-napa-investigation-delivery-20261116-bc940b6c.md) `document:napa-investigation-delivery-20261116`
- [Pedroza and Gregory discretionary-treatment comparison contract](../ac/document-pedroza-gregory-comparison-contract-20261116-acaa90d5.md) `document:pedroza-gregory-comparison-contract-20261116`
- [Pedroza and Gregory comparison: verified source quality and coverage limits](../cd/document-pedroza-gregory-comparison-data-quality-20261116-cd9bd2a1.md) `document:pedroza-gregory-comparison-data-quality-20261116`
- [Pedroza graph request, status and return verification](../72/document-pedroza-request-verification-2026-11-16-72958009.md) `document:pedroza-request-verification-2026-11-16`
- [Pedroza / Pedroxa investigation — Murray and Pedroza, canonical evidence and source graph](../../graph/pedroza-graph-4dca0885.md) `pedroza-graph`
- [Finish the approved Google database and storage cutover](../../task/task-build-google-storage-cutover-20261116-3f7c608b.md) `task:build-google-storage-cutover-20261116`
- [Napa County historical decision inventory and adversarial records audit](../../task/task-napa-countywide-records-acquisition-2026-11-16-faee2f8f.md) `task:napa-countywide-records-acquisition-2026-11-16`
- [Owner instruction to submit the discussed Napa County and City audit supplements](../../task/task-owner-request-napa-county-city-supplements-20261116-ef907e21.md) `task:owner-request-napa-county-city-supplements-20261116`
- [Pedroza and Gregory discretionary economic advantage comparison](../../task/task-pedroza-gregory-discretionary-comparison-bd095afa.md) `task:pedroza-gregory-discretionary-comparison`
- [Build the canonical Pedroza object graph and execution contracts](../../task/task-pedroza-owner-request-graph-592af864.md) `task:pedroza-owner-request:graph`
- [Deliver complete plain text and reconcile canonical facts with the site](../../task/task-pedroza-owner-request-plain-and-reconciliation-81e361b8.md) `task:pedroza-owner-request:plain-and-reconciliation`
- [Make requests, statuses and returns independently queryable](../../task/task-pedroza-owner-request-requests-9f7cfdc5.md) `task:pedroza-owner-request:requests`
- [Explain the graph through its own objects, requests and results](../../task/task-pedroza-owner-request-self-explanation-a316d362.md) `task:pedroza-owner-request:self-explanation`


## Links in (other → this)

**about** (3)

- [Pedroza / Pedroxa investigation — Murray and Pedroza, canonical evidence and source graph](../../graph/pedroza-graph-4dca0885.md) `pedroza-graph`
- [Make requests, statuses and returns independently queryable](../../task/task-pedroza-owner-request-requests-9f7cfdc5.md) `task:pedroza-owner-request:requests`
- [Explain the graph through its own objects, requests and results](../../task/task-pedroza-owner-request-self-explanation-a316d362.md) `task:pedroza-owner-request:self-explanation`


## Edit history

- 2026-11-16T09:00:03.399Z edit: Record verified request coverage, self-description and execution results.
- 2026-11-16T12:34:25.831Z edit: Reconcile the obtained Napa records, request coverage, new sourced facts and execution contracts; preserve original evidence and unresolved gaps
- 2026-11-16T14:10:12.933Z edit: Reconcile nine agency-receipt-verified submissions into the existing285-request coverage and production tracker; preserve original wording, private source evidence, pending scope and production gaps.
- 2026-11-16T16:32:57.613Z edit: Correct an inherited zero-submission statement and document existing canvas, donor/winery and follow-up scheduling limits; preserve sources, identities, counts and verification state.
- 2026-11-16T17:11:20.163Z edit: Attach measured execution proofs and update only their current status; preserve source gaps, original instructions and pending performance acceptance
