# agency_update:gmail:1a1fa6a23728ee6b

`agency_update:gmail:1a1fa6a23728ee6b` · type `agency_request_update` · [JSON](agency-update-gmail-1a1fa6a23728ee6b-78809643.json)

## Record

- **id**: agency_update:gmail:1a1fa6a23728ee6b
- **type**: agency_request_update
- **name**: agency_update:gmail:1a1fa6a23728ee6b
- **title**: Bay Area Air Quality Management District — agency response request:dodd-baaqmd-all
- **quote**: wanted to confirm that you submitted the request
- **src**: gmail:message:1a1fa6a23728ee6b
- **evidence_status**: source_reported
- **access**: owner_private
- **agency_label**: Bay Area Air Quality Management District
- **at**: 2026-11-20T19:23:38Z
- **created_at**: 2026-12-03T03:43:07.601Z
- **event**: agency_response
- **ingest_batch**: mail-update-2026-12-02
- **observed_details**: BAAQMD asked the requester to confirm that they had submitted the all-records request about Bill Dodd and which email address to use.
- **privacy_note**: Readable projection omits links carrying access credentials and private contact values. The original message remains in the owning mailbox.
- **provenance**: 

```json
[
 {
  "locator": "message body",
  "source_id": "source:gmail:message:1a1fa6a23728ee6b"
 }
]
```

- **provider_message_id**: 1a1fa6a23728ee6b
- **relations**: 

```json
[
 {
  "evidence": "gmail:message:1a1fa6a23728ee6b",
  "evidence_status": "source_reported",
  "relation": "about",
  "to": "person:bill-dodd"
 },
 {
  "evidence": "gmail:message:1a1fa6a23728ee6b",
  "evidence_status": "source_reported",
  "observed_at": "2026-11-20T19:23:38Z",
  "relation": "correspondence_for_request",
  "to": "request:dodd-baaqmd-all"
 }
]
```

- **request_id**: request:dodd-baaqmd-all
- **request_ids**: 

```json
[
 "request:dodd-baaqmd-all"
]
```

- **subject**: RE: Public records request — ALL retained Bill Dodd records [DODD-BAAQMD-ALL]
- **visibility**: public

## Links out (this → other)

**about** (1)

- [Bill Dodd](../person/08/person-bill-dodd-085e57fa.md) `person:bill-dodd`

**correspondence_for_request** (1)

- [Bay Area Air District — DODD-BAAQMD-ALL](../public_records_request/request-dodd-baaqmd-all-db81d8cf.md) `request:dodd-baaqmd-all`


## Edit history

- 2026-12-03T04:10:25.597Z edit: Correct request link (writer bug doubled the request id) and link public document copies.
