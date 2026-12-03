# mail:0:1a1d58906fb4a21c

`mail:0:1a1d58906fb4a21c` · type `outbound_message` · [JSON](mail-0-1a1d58906fb4a21c-0aecf63a.json)

## Record

- **id**: mail:0:1a1d58906fb4a21c
- **type**: outbound_message
- **name**: mail:0:1a1d58906fb4a21c
- **at**: 2026-11-13T15:31:29.000Z
- **attachment_metadata**: 

```json
[]
```

- **body_ref**: sha256:52fbcc7c7a7f5ddb0f8811148f3d87812baba33ffc21f44c5c3ca5907fecb775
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
  "source_id": "source:mail:0:1a1d58906fb4a21c"
 }
]
```

- **provider_message_id**: 1a1d58906fb4a21c
- **public_text**: 

```
To the City of Napa — City Clerk records custodian:

For November 6, 2012 through January 2, 2015, please provide existing electronic meeting and underlying agenda-item indexes, action summaries and roll calls for the City Council and any committee or joint body on which Alfredo Pedroza was appointed by the City. Include regular/special meetings, attendance, votes, consent item membership and pull-outs, abstentions and recusals, withdrawn/failed/continued matters, corrected minutes or action sheets, public closed-session report-outs, and appointment and delegation instruments, where maintained. Please include the index or field layout that links item IDs to attachments, final actions and contracts. Exact archive links that cover a series are welcome. Exclude the election/vacancy instruments already requested in 26-617, the three selected files in 26-620, and exact existing production under 20-105.

Please acknowledge receipt and provide a tracking number. Please provide existing, reasonably segregable, nonexempt electronic records in the native or routinely exported format where available. Exact links to complete records are welcome. Please identify any withheld categories and the basis for withholding, and refer me to the correct custodian for records you do not hold. No fees are authorized. If a fee might apply, please give an estimate and a free electronic or inspection alternative before incurring any charge. Please omit nonpublic personal information and produce readily available records in batches where practical. This request does not seek a new report or custom programming.

Thank you,
Cyrus Massoumi
[email omitted]
```

- **recipient**: clerk@cityofnapa.org
- **representation**: text/plain
- **request_id**: request:city-of-napa:PX-03
- **sender**: Cyrus Massoumi <[requester email]>
- **source_id**: source:mail:0:1a1d58906fb4a21c
- **subject**: California Public Records Act request PX-03 — City Council actions and appointments, 2012–January 2, 2015
- **verified_at**: 2026-11-16T08:49:14.899Z
- **visibility**: public

## Links out (this → other)

**correspondence_for_request** (1)

- [City Council actions and appointments, 2012–January 2, 2015](../public_records_request/request-city-of-napa-px-03-4f3c062f.md) `request:city-of-napa:PX-03`

**in_case** (1)

- [Pedroza / Pedroxa investigation — Murray and Pedroza, canonical evidence and source graph](../graph/pedroza-graph-4dca0885.md) `pedroza-graph`

**source_content** (1)

- [Source content 52fbcc7c7a7f](../source_content/c0/sha256-52fbcc7c7a7f5ddb0f8811148f3d87812baba33ffc21f44c5c3ca-c0f6250f.md) `sha256:52fbcc7c7a7f5ddb0f8811148f3d87812baba33ffc21f44c5c3ca5907fecb775`


## Edit history

- 2026-11-16T07:53:25.300Z edit: Reconcile canonical request, dated agency evidence and return references.
- 2026-11-16T08:49:15.654Z edit: Reconcile current evidence dates and missing request-return edges.
- 2026-12-03T12:32:44.172Z edit: Remove the requester's own e-mail address from the public projection (owner decision 2026-12-02). Message ids and dates are kept; the address is replaced with [requester email].
