# Build the canonical Pedroza object graph and execution contracts

`task:pedroza-owner-request:graph` · type `task` · [JSON](task-pedroza-owner-request-graph-592af864.json)

## Record

- **id**: task:pedroza-owner-request:graph
- **type**: task
- **title**: Build the canonical Pedroza object graph and execution contracts
- **acceptance_results**: 

```json
[
 {
  "evidence": "document:pedroza-request-verification-2026-11-16",
  "scope": "Canonical graph implementation and available-corpus traversal verified; unavailable original-source requirements remain open.",
  "state": "verified"
 }
]
```

- **created_at**: 2026-11-16T08:06:07.088Z
- **delivery_status**: Implementation verified for the available corpus; original-source totality remains open.
- **provenance**: 

```json
[
 {
  "locator": "Literal owner work request; display line breaks normalized",
  "source_id": "owner:current-chat"
 }
]
```

- **relations**: 

```json
[
 {
  "evidence": "owner:current-chat",
  "relation": "in_case",
  "to": "pedroza-graph"
 },
 {
  "evidence": "Delivered result; inspect linked verification",
  "relation": "about",
  "to": "pedroza-graph"
 },
 {
  "evidence": "Delivered result; inspect linked verification",
  "relation": "about",
  "to": "document:pedroza-reconciliation-2026-11-15"
 }
]
```

- **remaining_requirement**: Recover source volumes and originals explicitly enumerated in the graph coverage. Tested cases do not prove every possible future query or unlimited capacity.
- **request_class**: owner_instruction
- **result_ids**: 

```json
[
 "pedroza-graph",
 "document:pedroza-reconciliation-2026-11-15",
 "document:pedroza-request-verification-2026-11-16"
]
```

- **result_urls**: 

```json
[
 "https://miscsubjects.com/graph/pedroza.json",
 "https://miscsubjects.com/graph/object.json?id=pedroza-graph&depth=0",
 "https://miscsubjects.com/graph/pedroza.txt?view=owner_requests"
]
```

- **spec**: 

```
I want you to take the entire Pedroza data and project it onto the object graph so that you can query cleanly across ontologies - ie: Everything occurs only once as an object - Ie: Can query a fact, a person, a job, a politician, an entity, an email, a phone, and it can link to entire ontologies - Can query a word or anything - here is an example: I want you to make it so that you can show me an execution contract whereby you take every donor, every winery, every rich person, who has made a donation to Pedroza & then I should be able to for example query that person, and if the parameter of the query are something - like - wanting a parameter like politician / it would show Pedroza If including work - it would show their winery - if including relationships (and they’re really all relationships - would include their employees, email, phone number, parcels - I want you to make it so that you can show me a single winery - whereby - I can query the winery - and it’s json object shows the winery owner underneath it - and then I can query the winery owner - and its winery would show up underneath it - The facts would become part of ontologies for example - everything would be part of the object graph - that would allow for multiple degrees of hop to the center and out from - I want you to build that and then I want their to be all the execution contracts tested & proven and for you to give me a single json object block where any model who sees the self describing object would know how to do every possible thing on the graph - which i want to be an infinite json canvas & simultaneously json - this way - I want there to for example be the ability for the site to have - tons of articles about everything about everything going on in these subjects - ensure you don’t hallucinate - research my work to ensure you take what im requesting and deliver to me that actual return - whjich ought to also include the ability to make rest calls into the graph: And to interact with the tasks, interact with and make for across - new data - facts - etc - everything - text it al end to end and ensure it’s part of rhe object don’t bother returning until you can confirm it’s built -
```

- **state**: taken
- **verification_ref**: document:pedroza-request-verification-2026-11-16
- **visibility**: public
- **worker**: pedroza-graph-reconciliation

## Links out (this → other)

**about** (2)

- [Complete Pedroza graph and site reconciliation](../document/ca/document-pedroza-reconciliation-2026-11-15-cadfc4c1.md) `document:pedroza-reconciliation-2026-11-15`
- [Pedroza / Pedroxa investigation — Murray and Pedroza, canonical evidence and source graph](../graph/pedroza-graph-4dca0885.md) `pedroza-graph`

**in_case** (1)

- [Pedroza / Pedroxa investigation — Murray and Pedroza, canonical evidence and source graph](../graph/pedroza-graph-4dca0885.md) `pedroza-graph`


## Links in (other → this)

**about** (3)

- [Napa investigation — complete delivery register and remaining evidence requirements](../document/bc/document-napa-investigation-delivery-20261116-bc940b6c.md) `document:napa-investigation-delivery-20261116`
- [Pedroza requests, statuses, returns and object graph explanation](../document/52/document-pedroza-request-register-2026-11-15-52c04556.md) `document:pedroza-request-register-2026-11-15`
- [Pedroza / Pedroxa investigation — Murray and Pedroza, canonical evidence and source graph](../graph/pedroza-graph-4dca0885.md) `pedroza-graph`

**has_case_task** (1)

- [Pedroza / Pedroxa investigation — Murray and Pedroza, canonical evidence and source graph](../graph/pedroza-graph-4dca0885.md) `pedroza-graph`

**receipt_for_task** (1)

- [Pedroza graph request, status and return verification](../document/72/document-pedroza-request-verification-2026-11-16-72958009.md) `document:pedroza-request-verification-2026-11-16`


## Edit history

- 2026-11-16T08:06:07.539Z take: 
- 2026-11-16T09:00:04.067Z edit: Record verified request coverage, self-description and execution results.
