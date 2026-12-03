# correspondence:gmail:1a22f156cbf3ffef

`correspondence:gmail:1a22f156cbf3ffef` · type `agency_release_notice` · [JSON](correspondence-gmail-1a22f156cbf3ffef-ad5701a6.json)

## Record

- **id**: correspondence:gmail:1a22f156cbf3ffef
- **type**: agency_release_notice
- **name**: correspondence:gmail:1a22f156cbf3ffef
- **title**: California Department of Consumer Affairs — released request:dodd-dca-all
- **quote**: The Department discloses non-exempt records redacted of personal information exempt from disclosure
- **src**: gmail:message:1a22f156cbf3ffef
- **evidence_status**: source_reported
- **access**: owner_private
- **agency_label**: California Department of Consumer Affairs
- **at**: 2026-12-01T00:50:57Z
- **created_at**: 2026-12-03T02:59:26.980Z
- **event**: released
- **from_as_retained**: DCA Legal Affairs Division
- **ingest_batch**: mail-update-2026-12-02
- **observed_details**: 

```
The Department of Consumer Affairs answered the all-records request about Bill Dodd. It withheld complaint-investigation records under the Information Practices Act (Civ. Code 1798.40) and licensing investigatory files under Gov. Code 7923.600(a), and released non-exempt records, redacted for personal information, in a Box folder. The folder's files have not yet been downloaded into the graph.
```

- **privacy_note**: Readable projection omits links carrying access credentials and private contact values. The original message remains in the owning mailbox.
- **provenance**: 

```json
[
 {
  "locator": "message body",
  "source_id": "source:gmail:message:1a22f156cbf3ffef"
 }
]
```

- **provider_message_id**: 1a22f156cbf3ffef
- **relations**: 

```json
[
 {
  "evidence": "gmail:message:1a22f156cbf3ffef",
  "evidence_status": "verified_return_bytes",
  "observed_at": "2026-12-01T00:50:57Z",
  "relation": "has_attachment",
  "to": "doc:a50b13501342ebc36d0c2074355a17199f764f2517fefa97afbd2f0e53c234b2"
 },
 {
  "evidence": "gmail:message:1a22f156cbf3ffef",
  "evidence_status": "source_reported",
  "relation": "about",
  "to": "person:bill-dodd"
 },
 {
  "evidence": "gmail:message:1a22f156cbf3ffef",
  "evidence_status": "source_reported",
  "observed_at": "2026-12-01T00:50:57Z",
  "relation": "correspondence_for_request",
  "to": "request:california-department-of-consumer-affairs:request:dodd-dca-all"
 }
]
```

- **request_id**: request:dodd-dca-all
- **request_ids**: 

```json
[
 "request:dodd-dca-all"
]
```

- **subject**: Response to Cyrus Massoumi Public Records Act Request
- **visibility**: public

## Links out (this → other)

**about** (1)

- [Bill Dodd](../person/08/person-bill-dodd-085e57fa.md) `person:bill-dodd`

**correspondence_for_request** (1)

- [California Department of Consumer Affairs — DODD-DCA-ALL](../public_records_request/request-dodd-dca-all-43bf0aa3.md) `request:dodd-dca-all`

**has_attachment** (1)

- [2026 11-30 PRA Resp Ltr - C Massoumi.pdf](../released_agency_document/doc-a50b13501342ebc36d0c2074355a17199f764f2517fefa97afbd2f0e-52ba208f.md) `doc:a50b13501342ebc36d0c2074355a17199f764f2517fefa97afbd2f0e53c234b2`


## Edit history

- 2026-12-03T03:55:46.125Z edit: Correct request link (writer bug doubled the request id) and link public document copies.
