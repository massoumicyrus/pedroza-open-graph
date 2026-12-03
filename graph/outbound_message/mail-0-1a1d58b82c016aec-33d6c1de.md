# mail:0:1a1d58b82c016aec

`mail:0:1a1d58b82c016aec` · type `outbound_message` · [JSON](mail-0-1a1d58b82c016aec-33d6c1de.json)

## Record

- **id**: mail:0:1a1d58b82c016aec
- **type**: outbound_message
- **name**: mail:0:1a1d58b82c016aec
- **at**: 2026-11-13T15:34:12.000Z
- **attachment_metadata**: 

```json
[]
```

- **body_ref**: sha256:92a93bd0f418ff6cb7915742547b97df76b02b0d20a5e0dfebdda9d88059aa01
- **cc**: 
- **date_note**: Source event time is retained separately; this verified_at records canonical reconciliation, not the source event.
- **labels**: 

```json
[
 "SENT"
]
```

- **observed_at**: `null`
- **observed_request_state**: Sent — provider message observed
- **privacy_note**: Readable projection omits links carrying access credentials and private contact values. The original message remains in the owning mailbox.
- **provenance**: 

```json
[
 {
  "source_id": "source:mail:0:1a1d58b82c016aec"
 }
]
```

- **provider_message_id**: 1a1d58b82c016aec
- **public_text**: 

```
To the Association of Bay Area Governments records custodian:

Please route this written request to the public records coordinator for the named agency. The online submission form requires a portal account. Please confirm receipt and provide the reference number when assigned.

Please provide existing appointment, committee assignment, attendance and action indexes identifying Alfredo Pedroza in an official ABAG capacity during 2015–January 2025. Where the records confirm participation, please provide the corresponding item IDs, motion and roll call records, recusals and public action documents. For matched housing or RHNA actions, please include existing methodology/alternatives, local submissions, appeals, resulting Napa-area allocations and ABAG-held allocation transmittals. Limit the request to records held by ABAG and exclude duplicate City/County copies where already public.

Please acknowledge receipt and provide a tracking number. Please provide existing, reasonably segregable, nonexempt electronic records in the native or routinely exported format where available. Exact links to complete records are welcome. Please identify any withheld categories and the basis for withholding, and refer me to the correct custodian for records you do not hold. No fees are authorized. If a fee might apply, please give an estimate and a free electronic or inspection alternative before incurring any charge. Please omit nonpublic personal information and produce readily available records in batches where practical. This request does not seek a new report or custom programming.

Thank you,
Cyrus Massoumi
[email omitted]
```

- **recipient**: info@bayareametro.gov
- **representation**: text/plain
- **request_id**: request:association-of-bay-area-governments:PX-11
- **sender**: Cyrus Massoumi <[requester email]>
- **source_id**: source:mail:0:1a1d58b82c016aec
- **subject**: California Public Records Act request PX-11 — Pedroza ABAG service and RHNA action records
- **verified_at**: 2026-11-16T08:49:31.922Z
- **visibility**: public

## Links out (this → other)

**correspondence_for_request** (1)

- [Pedroza ABAG service and RHNA action records](../public_records_request/request-association-of-bay-area-governments-px-11-78dfe77a.md) `request:association-of-bay-area-governments:PX-11`

**in_case** (1)

- [Pedroza / Pedroxa investigation — Murray and Pedroza, canonical evidence and source graph](../graph/pedroza-graph-4dca0885.md) `pedroza-graph`

**source_content** (1)

- [Source content 92a93bd0f418](../source_content/cc/sha256-92a93bd0f418ff6cb7915742547b97df76b02b0d20a5e0dfebdda-cc8ad22c.md) `sha256:92a93bd0f418ff6cb7915742547b97df76b02b0d20a5e0dfebdda9d88059aa01`


## Edit history

- 2026-11-16T07:53:23.044Z edit: Reconcile canonical request, dated agency evidence and return references.
- 2026-11-16T08:49:33.137Z edit: Reconcile current evidence dates and missing request-return edges.
- 2026-12-03T12:33:17.000Z edit: Remove the requester's own e-mail address from the public projection (owner decision 2026-12-02). Message ids and dates are kept; the address is replaced with [requester email].
