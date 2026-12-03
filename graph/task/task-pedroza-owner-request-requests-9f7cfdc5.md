# Make requests, statuses and returns independently queryable

`task:pedroza-owner-request:requests` · type `task` · [JSON](task-pedroza-owner-request-requests-9f7cfdc5.json)

## Record

- **id**: task:pedroza-owner-request:requests
- **type**: task
- **title**: Make requests, statuses and returns independently queryable
- **acceptance_results**: 

```json
[
 {
  "evidence": "document:pedroza-request-verification-2026-11-16",
  "scope": "145 agency request objects, 75 linked returns, current native task states, and actual return byte checks.",
  "state": "verified"
 }
]
```

- **created_at**: 2026-11-16T08:06:09.597Z
- **delivery_status**: Implemented and verified; completion receipt linked.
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
  "to": "document:pedroza-request-register-2026-11-15"
 }
]
```

- **request_class**: owner_instruction
- **result_ids**: 

```json
[
 "document:pedroza-request-register-2026-11-15",
 "document:pedroza-request-verification-2026-11-16"
]
```

- **result_urls**: 

```json
[
 "https://miscsubjects.com/graph/pedroza.txt?view=requests",
 "https://miscsubjects.com/graph/canvas?root=document%3Apedroza-request-register-2026-11-15"
]
```

- **spec**: i want all of the requests which have been made, their statuses, and the returns, where applicable, to also be queryable & on it
- **state**: done
- **verification_ref**: document:pedroza-request-verification-2026-11-16
- **visibility**: public
- **worker**: pedroza-graph-reconciliation

## Links out (this → other)

**about** (1)

- [Pedroza requests, statuses, returns and object graph explanation](../document/52/document-pedroza-request-register-2026-11-15-52c04556.md) `document:pedroza-request-register-2026-11-15`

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

- 2026-11-16T08:06:10.033Z take: 
- 2026-11-16T09:00:06.036Z edit: Record verified request coverage, self-description and execution results.
- 2026-11-16T09:02:38.126Z complete: 
