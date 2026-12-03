# mail:0:1a1d58789ffdff57

`mail:0:1a1d58789ffdff57` · type `outbound_message` · [JSON](mail-0-1a1d58789ffdff57-4ca6a56e.json)

## Record

- **id**: mail:0:1a1d58789ffdff57
- **type**: outbound_message
- **name**: mail:0:1a1d58789ffdff57
- **at**: 2026-11-13T15:29:51.000Z
- **attachment_metadata**: 

```json
[]
```

- **body_ref**: sha256:6addff9d7fec41c70fe8d0c18b526c9c2c89141b6e3e67b28f3c11094f896bed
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
  "source_id": "source:mail:0:1a1d58789ffdff57"
 }
]
```

- **provider_message_id**: 1a1d58789ffdff57
- **public_text**: 

```
To the San Francisco Bay Regional Water Quality Control Board records custodian:

For Clover Flat Landfill, SWIS 28-AA-0002, please provide the Regional Board’s releasable waste discharge requirements and modifications, final inspection and sampling reports for the 2019 spill and the October 2022–November 2024 investigation, final notices/orders, compliance and operator-transfer determinations and existing verification of settlement or corrective-action milestones through November 11, 2026. Please provide exact links for the posted report or identical public documents and exclude confidential complainant data.

Please acknowledge receipt and provide a tracking number. Please provide existing, reasonably segregable, nonexempt electronic records in the native or routinely exported format where available. Exact links to complete records are welcome. Please identify any withheld categories and the basis for withholding, and refer me to the correct custodian for records you do not hold. No fees are authorized. If a fee might apply, please give an estimate and a free electronic or inspection alternative before incurring any charge. Please omit nonpublic personal information and produce readily available records in batches where practical. This request does not seek a new report or custom programming.

Thank you,
Cyrus Massoumi
[email omitted]
```

- **recipient**: RB2-PRA-Request@waterboards.ca.gov
- **representation**: text/plain
- **request_id**: request:san-francisco-bay-regional-water-quality-control-board:PX-19
- **sender**: Cyrus Massoumi <[requester email]>
- **source_id**: source:mail:0:1a1d58789ffdff57
- **subject**: California Public Records Act request PX-19 — Clover Flat state permit, inspections and final compliance
- **verified_at**: 2026-11-16T08:49:11.392Z
- **visibility**: public

## Links out (this → other)

**correspondence_for_request** (1)

- [Clover Flat state permit, inspections and final compliance](../public_records_request/request-san-francisco-bay-regional-water-quality-control-boa-ec70947c.md) `request:san-francisco-bay-regional-water-quality-control-board:PX-19`

**in_case** (1)

- [Pedroza / Pedroxa investigation — Murray and Pedroza, canonical evidence and source graph](../graph/pedroza-graph-4dca0885.md) `pedroza-graph`

**source_content** (1)

- [Source content 6addff9d7fec](../source_content/3d/sha256-6addff9d7fec41c70fe8d0c18b526c9c2c89141b6e3e67b28f3c1-3d25413b.md) `sha256:6addff9d7fec41c70fe8d0c18b526c9c2c89141b6e3e67b28f3c11094f896bed`


## Edit history

- 2026-11-16T07:53:26.187Z edit: Reconcile canonical request, dated agency evidence and return references.
- 2026-11-16T08:49:12.408Z edit: Reconcile current evidence dates and missing request-return edges.
- 2026-12-03T12:32:12.942Z edit: Remove the requester's own e-mail address from the public projection (owner decision 2026-12-02). Message ids and dates are kept; the address is replaced with [requester email].
