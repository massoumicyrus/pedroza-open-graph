# Pedroza graph request, status and return verification

`document:pedroza-request-verification-2026-11-16` · type `document` · [JSON](document-pedroza-request-verification-2026-11-16-72958009.json)

## Record

- **id**: document:pedroza-request-verification-2026-11-16
- **type**: document
- **name**: Pedroza graph request, status and return verification
- **title**: Pedroza graph request, status and return verification
- **browser**: 

```json
{
 "recorded_at": "2026-11-16T08:54:43.733Z",
 "tests": [
  {
   "check": "protocol links to request register canvas",
   "passed": true,
   "url": "https://miscsubjects.com/a/pedroza-protocol"
  },
  {
   "check": "owner instructions plain-text view opens with full instructions",
   "objects": 6,
   "passed": true,
   "relationships": 17,
   "snapshot_revision": 694
  },
  {
   "check": "word search 26-1578",
   "passed": true,
   "total": 50,
   "visible": 30
  },
  {
   "check": "returned document expands to originating request and agency notice",
   "document": "document:nextrequest:napa-county:74101511",
   "passed": true,
   "request": "request:napa-county:26-1578"
  },
  {
   "check": "originating request expands to returns",
   "passed": true,
   "related": 29
  },
  {
   "characters": 309661,
   "check": "Copy JSON clipboard parses and contains request and return",
   "objects": 34,
   "passed": true
  },
  {
   "check": "390px canvas body fits and graph scrolls",
   "passed": true
  },
  {
   "check": "390px protocol body fits",
   "passed": true
  },
  {
   "check": "self-explanation visible in canvas JSON",
   "fields": 12,
   "passed": true
  }
 ]
}
```

- **counts**: 

```json
{
 "agency_requests": 145,
 "canonical_facts_reconciled": 95,
 "evidenced_submissions_or_responses": 139,
 "linked_returns": 75,
 "narrative_articles": 15,
 "native_task_states_verified": 21,
 "new_byte_verified_returns": 42,
 "new_byte_verified_total": 34568534,
 "owner_instructions": 4,
 "returned_emails": 6,
 "returned_files": 69,
 "source_reported_unverified": 5,
 "unfiled_drafts": 1
}
```

- **created_at**: 2026-11-16T09:00:02.454Z
- **earlier_reconciliation_ref**: document:pedroza-reconciliation-2026-11-15
- **final_verification_url**: https://miscsubjects.com/graph/pedroza.json#/verification/request_register
- **mcp**: 

```json
[
 {
  "call_id": "09827c23-581f-436a-af66-778ff9205381",
  "name": "mcp_request_returns",
  "passed": true,
  "receipts": [
   "/a/invocation-64c620f6ca10f8e3f8dfe9df813a8352a6894f452c646401038335376099fd3b.json"
  ],
  "revision": 694
 },
 {
  "call_id": "26ef2b11-75b3-45d2-b05b-0e6daa52b468",
  "name": "mcp_owner_instruction",
  "passed": true,
  "receipts": [
   "/a/invocation-675b50ae9a7323a3a6cf8c40ea8a30f4b0884cb0251b218e5ece40edf3a0079e.json"
  ],
  "revision": 694
 },
 {
  "call_id": "ad292aed-c424-4f92-ab99-23fd05928fa5",
  "name": "mcp_self_explaining_contract",
  "passed": true,
  "receipts": [
   "/a/invocation-3c82d229c0eaacdcc5d12f995df3b81acd8ef018f44df11ed363f23b1dbd68c6.json"
  ],
  "revision": 694
 },
 {
  "call_id": "be857a33-7917-4be9-9355-6f44a25c95f9",
  "id": "task:pedroza-owner-request:self-explanation",
  "name": "mcp_owner_task_completion",
  "passed": true,
  "receipts": [
   "/a/invocation-cdb77226054971a60347985b6aa9feb268afa429586c4683f2313f06ceca90b7.json"
  ],
  "revision": 860,
  "scope": {
   "graph": "pedroza",
   "op": "mutate"
  }
 }
]
```

- **original_byte_verification**: 

```json
{
 "at": "2026-11-16T08:10:27.951Z",
 "tests": [
  {
   "bytes": 14353,
   "name": "retained_return_bytes_document:nextrequest:napa-county:74101512",
   "passed": true,
   "sha256": "4b5d84a4396e75f2cf24be38410b76d5ab443dc1d7a41c2437929fb1103d5f8f"
  },
  {
   "bytes": 15091,
   "name": "retained_return_bytes_document:nextrequest:napa-county:74101516",
   "passed": true,
   "sha256": "65cadf0f67a9743769928c963d7908a80910d3372e6cb63baa96f1998b33a164"
  },
  {
   "bytes": 15279,
   "name": "retained_return_bytes_document:nextrequest:napa-county:74101519",
   "passed": true,
   "sha256": "2511a176cd440abd8d5fc364137199e0508e977383b6c378a90d101fd078c865"
  },
  {
   "bytes": 15350,
   "name": "retained_return_bytes_document:nextrequest:napa-county:74101520",
   "passed": true,
   "sha256": "2e2d75f3015014c71d88e6d30ccbfba5c6fc42b9c24fc354e38e615fed238daa"
  },
  {
   "bytes": 25519,
   "name": "retained_return_bytes_document:nextrequest:napa-county:74101521",
   "passed": true,
   "sha256": "b95ad6e2af55255a1547e32ede3c05306250ed54b52c7d5ee219f65fa50a038f"
  },
  {
   "bytes": 15322,
   "name": "retained_return_bytes_document:nextrequest:napa-county:74101522",
   "passed": true,
   "sha256": "f79e6e7f1519a8dd230f147b1ab31882986a09dccb34480e4a72665e81007da5"
  },
  {
   "bytes": 22703,
   "name": "retained_return_bytes_document:nextrequest:napa-county:74101523",
   "passed": true,
   "sha256": "319fc7da176b352d356c694d7a09d0d519c1ae8d0e188cc2ecd75ddf9b97950a"
  },
  {
   "bytes": 85408,
   "name": "retained_return_bytes_document:nextrequest:napa-county:74101524",
   "passed": true,
   "sha256": "4a7bf47b7d14459b10c3f256d67d106f8ac0f6076e806e449957e49356c3fc3f"
  },
  {
   "bytes": 663176,
   "name": "retained_return_bytes_document:nextrequest:napa-county:74101525",
   "passed": true,
   "sha256": "a35f31afda2ea74626d26d0a995bc7d740087bbef06f306adc68b23a0df5519a"
  },
  {
   "bytes": 74070,
   "name": "retained_return_bytes_document:nextrequest:napa-county:74101526",
   "passed": true,
   "sha256": "37dd052493a83c8db19ac66292bbae199b82cf0b7f4087717272748df757b33d"
  },
  {
   "bytes": 44770,
   "name": "retained_return_bytes_document:nextrequest:napa-county:74101527",
   "passed": true,
   "sha256": "a6601709fd2506c27fceef1d0726f4eee9567a2274d1f62a039c2fee626e96c2"
  },
  {
   "bytes": 78444,
   "name": "retained_return_bytes_document:nextrequest:napa-county:74098568",
   "passed": true,
   "sha256": "488ee6d8fa50adf328f428ef34a36ed93be090eb29f44d0d62db0c4d8ad41311"
  },
  {
   "bytes": 139920,
   "name": "retained_return_bytes_document:nextrequest:napa-county:74101542",
   "passed": true,
   "sha256": "efe7ec24ffe5f3a8710fdade97834911f5a645aecd1539918b05d91fcf2e5905"
  },
  {
   "bytes": 101985,
   "name": "retained_return_bytes_document:nextrequest:napa-county:74101511",
   "passed": true,
   "sha256": "bda01cb0b0ef864abc4a1784f062a7d1b22e11da4830d50881fbd300d5f14327"
  },
  {
   "bytes": 1568888,
   "name": "retained_return_bytes_document:nextrequest:napa-county:74101513",
   "passed": true,
   "sha256": "71f77ac829b1024e577c60008283d44667756498e74370256d728084d3450ef2"
  },
  {
   "bytes": 366683,
   "name": "retained_return_bytes_document:nextrequest:napa-county:74101514",
   "passed": true,
   "sha256": "1d47c256c95afb34a47594563cc4a4130cd8a5a0470673ed9654bd2012502131"
  },
  {
   "bytes": 397162,
   "name": "retained_return_bytes_document:nextrequest:napa-county:74101515",
   "passed": true,
   "sha256": "d89915c19dc3d2cb93fb88b14281cf776608d0bb38cd42e2146b01b00ba414da"
  },
  {
   "bytes": 165268,
   "name": "retained_return_bytes_document:nextrequest:napa-county:74101517",
   "passed": true,
   "sha256": "93ea5d551c121a41639813743ce7b265b19deb4e3c4c73943b805c139bcf9c08"
  },
  {
   "bytes": 663493,
   "name": "retained_return_bytes_document:nextrequest:napa-county:74101518",
   "passed": true,
   "sha256": "af0726db9b0d5ea740df16d587fad7c80eab312d1bc05b744c2171c95f6f79ee"
  },
  {
   "bytes": 215593,
   "name": "retained_return_bytes_document:nextrequest:napa-county:74101528",
   "passed": true,
   "sha256": "0c5c691cf82a3f7029954af352d61986c2d1110d72569fcb0ad2c6959c983ed2"
  },
  {
   "bytes": 325587,
   "name": "retained_return_bytes_document:nextrequest:napa-county:74101529",
   "passed": true,
   "sha256": "0d272db3720fccf1fe0819ef85a8d9700759810dc5ca4730b14bebfb777f5042"
  },
  {
   "bytes": 181759,
   "name": "retained_return_bytes_document:nextrequest:napa-county:74101530",
   "passed": true,
   "sha256": "9c4e780c7a477b143c2dabc74f0f26bc6c8944cc127eeb4f3c9a5993251c04c8"
  },
  {
   "bytes": 560125,
   "name": "retained_return_bytes_document:nextrequest:napa-county:74101531",
   "passed": true,
   "sha256": "a243f64c06ad0af28fbb0bd05cad05c95102a6ee27eee984d948a119df7e6bc7"
  },
  {
   "bytes": 989958,
   "name": "retained_return_bytes_document:nextrequest:napa-county:74101532",
   "passed": true,
   "sha256": "c43a3dd9ddc7ac5086c1dcb3b3934ad561c80e8d45eea91c9c1024abfd873699"
  },
  {
   "bytes": 997966,
   "name": "retained_return_bytes_document:nextrequest:napa-county:74101533",
   "passed": true,
   "sha256": "2714b48c980262673bdf5b5317a7a56229fd87d8f293915a103a1600f4411284"
  },
  {
   "bytes": 13817783,
   "name": "retained_return_bytes_document:nextrequest:napa-county:74101534",
   "passed": true,
   "sha256": "9b57bc58389ad2ebc1bafb5d56be4ea501de4cd3abcf8b61351dd881937f58d1"
  },
  {
   "bytes": 2045,
   "name": "retained_return_bytes_correspondence:agency-return:ced3ccafbe8cd9efda00fd846ed6430d98f127fc224c521babf5a6c6cd36e567",
   "passed": true,
   "sha256": "ced3ccafbe8cd9efda00fd846ed6430d98f127fc224c521babf5a6c6cd36e567"
  },
  {
   "bytes": 2215592,
   "name": "retained_return_bytes_doc:f5e6e7c4010dd1590001f9f1ab529275bc8e196917e4732d250047112d32bb8b",
   "passed": true,
   "sha256": "f5e6e7c4010dd1590001f9f1ab529275bc8e196917e4732d250047112d32bb8b"
  },
  {
   "bytes": 1554,
   "name": "retained_return_bytes_correspondence:agency-return:92e0d0167851b1760385f3f4f590e19999dc5a59b47fb232a56a4fcba49eb286",
   "passed": true,
   "sha256": "92e0d0167851b1760385f3f4f590e19999dc5a59b47fb232a56a4fcba49eb286"
  },
  {
   "bytes": 1564,
   "name": "retained_return_bytes_correspondence:agency-return:b1093a561bd8642834598c6ad7dcea30c075f1d467127911a10bb7e91dffaac4",
   "passed": true,
   "sha256": "b1093a561bd8642834598c6ad7dcea30c075f1d467127911a10bb7e91dffaac4"
  },
  {
   "bytes": 195514,
   "name": "retained_return_bytes_doc:d4adce430a0143c1bdc62ac415cb06372d5eaa9acd74bff423537ebbc3c68269",
   "passed": true,
   "sha256": "d4adce430a0143c1bdc62ac415cb06372d5eaa9acd74bff423537ebbc3c68269"
  },
  {
   "bytes": 8946644,
   "name": "retained_return_bytes_doc:3baae5c99011083539558524935ea84cfc4726945fa184d31debca5509f4d9e2",
   "passed": true,
   "sha256": "3baae5c99011083539558524935ea84cfc4726945fa184d31debca5509f4d9e2"
  },
  {
   "bytes": 542,
   "name": "retained_return_bytes_correspondence:agency-return:bfec778e71c3c174d5e6314724e0e6b6deee34abf1d566cbf1ffc08bc5d32a92",
   "passed": true,
   "sha256": "bfec778e71c3c174d5e6314724e0e6b6deee34abf1d566cbf1ffc08bc5d32a92"
  },
  {
   "bytes": 52699,
   "name": "retained_return_bytes_doc:2ee1afaf8e26d5659238eec16d54cdfed5428c130206198b50d090929d682f8e",
   "passed": true,
   "sha256": "2ee1afaf8e26d5659238eec16d54cdfed5428c130206198b50d090929d682f8e"
  },
  {
   "bytes": 21510,
   "name": "retained_return_bytes_doc:b1b9088c47733ac25d8504448da54bcd7bdd2b11f5a2846a0a92c51a25ed9f64",
   "passed": true,
   "sha256": "b1b9088c47733ac25d8504448da54bcd7bdd2b11f5a2846a0a92c51a25ed9f64"
  },
  {
   "bytes": 1811,
   "name": "retained_return_bytes_correspondence:agency-return:b7d1c1e7b0c9f1c8363b0523be2d5792ce06933d9c9d788a7747fc077f5f0335",
   "passed": true,
   "sha256": "b7d1c1e7b0c9f1c8363b0523be2d5792ce06933d9c9d788a7747fc077f5f0335"
  },
  {
   "bytes": 248085,
   "name": "retained_return_bytes_doc:2c8a30cb4177f0f8d1510fc3c7541ebde8ef12f443dd620cf151e9ddb470a3a4",
   "passed": true,
   "sha256": "2c8a30cb4177f0f8d1510fc3c7541ebde8ef12f443dd620cf151e9ddb470a3a4"
  },
  {
   "bytes": 231431,
   "name": "retained_return_bytes_doc:f6048970a62dceb3fa06bb036185a535ffae8819529a039ceda795c2cc4b139e",
   "passed": true,
   "sha256": "f6048970a62dceb3fa06bb036185a535ffae8819529a039ceda795c2cc4b139e"
  },
  {
   "bytes": 228980,
   "name": "retained_return_bytes_doc:d96f299cba93bc59120122ab2c8e60079142e9b8e3d3078c321cef1e68aa8346",
   "passed": true,
   "sha256": "d96f299cba93bc59120122ab2c8e60079142e9b8e3d3078c321cef1e68aa8346"
  },
  {
   "bytes": 469,
   "name": "retained_return_bytes_correspondence:agency-return:e1711d43bdeb6466b25315b35644b9910e9231c0d26caaef084cc2d559e06194",
   "passed": true,
   "sha256": "e1711d43bdeb6466b25315b35644b9910e9231c0d26caaef084cc2d559e06194"
  },
  {
   "bytes": 430715,
   "name": "retained_return_bytes_doc:e13f96079184cae377d059461bb8385fc2ac130a8814b2e7838e8fb603211068",
   "passed": true,
   "sha256": "e13f96079184cae377d059461bb8385fc2ac130a8814b2e7838e8fb603211068"
  },
  {
   "bytes": 427724,
   "name": "retained_return_bytes_doc:3a2e891540d2d8ee8f9d04d15ffb9a89cdf69a0e7fa75f86d03ee03b82c1816c",
   "passed": true,
   "sha256": "3a2e891540d2d8ee8f9d04d15ffb9a89cdf69a0e7fa75f86d03ee03b82c1816c"
  },
  {
   "name": "private_return_container_requires_owner",
   "passed": true
  }
 ]
}
```

- **owner_complete_plain_text**: 

```json
{
 "access": "owner_authorized",
 "at": "2026-11-16T08:59:30.764Z",
 "bytes": 317392891,
 "dataset": "ccd6f8a574d25eac3508175df8a97529f43bc62a0a059fe8f4009c98c019dec4",
 "duplicates": 0,
 "footer": "EXPORT COMPLETE: objects=75541 relationships=115822 dataset=ccd6f8a574d25eac3508175df8a97529f43bc62a0a059fe8f4009c98c019dec4 live_revision=850",
 "objects": 75541,
 "relationships": 115822,
 "revision": "850",
 "sha256": "3233d13cadc2df0883aa9bfe709c73145a9f4d19cbcf18105cab76a997995cf7",
 "status": 200,
 "url": "https://miscsubjects.com/graph/pedroza.txt"
}
```

- **owner_completion**: 

```json
{
 "all_result_references_resolve": true,
 "tasks": [
  {
   "delivery_status": "Implementation verified for the available corpus; original-source totality remains open.",
   "id": "task:pedroza-owner-request:graph",
   "json": "https://miscsubjects.com/graph/object.json?id=task%3Apedroza-owner-request%3Agraph",
   "result_ids": [
    "pedroza-graph",
    "document:pedroza-reconciliation-2026-11-15",
    "document:pedroza-request-verification-2026-11-16"
   ],
   "state": "taken",
   "verification_ref": "document:pedroza-request-verification-2026-11-16"
  },
  {
   "delivery_status": "Implemented and verified; completion receipt linked.",
   "id": "task:pedroza-owner-request:plain-and-reconciliation",
   "json": "https://miscsubjects.com/graph/object.json?id=task%3Apedroza-owner-request%3Aplain-and-reconciliation",
   "result_ids": [
    "document:pedroza-reconciliation-2026-11-15",
    "document:pedroza-request-verification-2026-11-16"
   ],
   "state": "done",
   "verification_ref": "document:pedroza-request-verification-2026-11-16"
  },
  {
   "delivery_status": "Implemented and verified; completion receipt linked.",
   "id": "task:pedroza-owner-request:requests",
   "json": "https://miscsubjects.com/graph/object.json?id=task%3Apedroza-owner-request%3Arequests",
   "result_ids": [
    "document:pedroza-request-register-2026-11-15",
    "document:pedroza-request-verification-2026-11-16"
   ],
   "state": "done",
   "verification_ref": "document:pedroza-request-verification-2026-11-16"
  },
  {
   "delivery_status": "Implemented and verified; completion receipt linked.",
   "id": "task:pedroza-owner-request:self-explanation",
   "json": "https://miscsubjects.com/graph/object.json?id=task%3Apedroza-owner-request%3Aself-explanation",
   "result_ids": [
    "pedroza-graph",
    "document:pedroza-request-register-2026-11-15",
    "document:pedroza-request-verification-2026-11-16"
   ],
   "state": "done",
   "verification_ref": "document:pedroza-request-verification-2026-11-16"
  }
 ],
 "verified_at": "2026-11-16T09:04:01.438Z"
}
```

- **pending_final_checks**: 

```json
[]
```

- **persistence**: 

```json
{
 "checked_at": "2026-11-16T09:06:04.296Z",
 "counts": {
  "canonical_objects": 75542,
  "identity_aliases": 12,
  "relationships": 115827
 },
 "failed": [],
 "revision": 861,
 "tests": [
  {
   "name": "self explaining contract survives restart",
   "passed": true
  },
  {
   "name": "owner completions and original-source gap persist",
   "passed": true
  },
  {
   "name": "request returns persist",
   "passed": true
  },
  {
   "detail": {
    "bytes": 13817783,
    "id": "document:nextrequest:napa-county:74101534",
    "sha256": "9b57bc58389ad2ebc1bafb5d56be4ea501de4cd3abcf8b61351dd881937f58d1"
   },
   "name": "largest original binary survives restart byte for byte",
   "passed": true
  },
  {
   "name": "private original remains private",
   "passed": true
  },
  {
   "name": "94 pages and both OCR failures persist",
   "passed": true
  },
  {
   "name": "public protocol retains request and self explanation links",
   "passed": true
  },
  {
   "name": "verification receipt and source widgets remain addressable",
   "passed": true
  }
 ]
}
```

- **provenance**: 

```json
[
 {
  "locator": "Actual deployed API, MCP, browser, source byte and complete export checks",
  "source_id": "document:pedroza-request-register-2026-11-15"
 }
]
```

- **public_complete_plain_text**: 

```json
{
 "at": "2026-11-16T09:08:33.279Z",
 "bytes": 268282747,
 "dataset": "ccd6f8a574d25eac3508175df8a97529f43bc62a0a059fe8f4009c98c019dec4",
 "duplicates": 0,
 "footer": "EXPORT COMPLETE: objects=75458 relationships=115743 dataset=ccd6f8a574d25eac3508175df8a97529f43bc62a0a059fe8f4009c98c019dec4 live_revision=861",
 "objects": 75458,
 "relationships": 115743,
 "revision": "861",
 "sha256": "8e67816406dc3c68e2bfb29da50e9adabc676601e925127e019dfcc4795a6316",
 "status": 200,
 "url": "https://miscsubjects.com/graph/pedroza.txt"
}
```

- **relations**: 

```json
[
 {
  "evidence": "Actual verification results recorded in this document.",
  "evidence_status": "executed_and_observed",
  "relation": "receipt_for_task",
  "to": "task:pedroza-owner-request:graph"
 },
 {
  "evidence": "Actual verification results recorded in this document.",
  "evidence_status": "executed_and_observed",
  "relation": "receipt_for_task",
  "to": "task:pedroza-owner-request:plain-and-reconciliation"
 },
 {
  "evidence": "Actual verification results recorded in this document.",
  "evidence_status": "executed_and_observed",
  "relation": "receipt_for_task",
  "to": "task:pedroza-owner-request:requests"
 },
 {
  "evidence": "Actual verification results recorded in this document.",
  "evidence_status": "executed_and_observed",
  "relation": "receipt_for_task",
  "to": "task:pedroza-owner-request:self-explanation"
 }
]
```

- **rest**: 

```json
{
 "at": "2026-11-16T08:54:55.451Z",
 "complete": true,
 "counts": {
  "owner_requests": 4,
  "requests": 145,
  "returned_records": 75,
  "submission_states": {
   "agency_receipt_verified": 82,
   "agency_response_observed": 5,
   "not_filed": 1,
   "sent_message_verified": 52,
   "source_reported_unverified": 5
  }
 },
 "failed": [],
 "tests": [
  {
   "name": "145 unique request objects",
   "passed": true
  },
  {
   "detail": {
    "agency_receipt_verified": 82,
    "agency_response_observed": 5,
    "not_filed": 1,
    "sent_message_verified": 52,
    "source_reported_unverified": 5
   },
   "name": "submission evidence states preserved",
   "passed": true
  },
  {
   "name": "all request statuses reconciled",
   "passed": true
  },
  {
   "detail": {
    "requests_with_returns": 9,
    "returns": 75
   },
   "name": "75 distinct returned records linked",
   "passed": true
  },
  {
   "name": "all return targets resolve",
   "passed": true
  },
  {
   "name": "69 files and 6 returned emails",
   "passed": true
  },
  {
   "detail": {
    "returns": 1
   },
   "name": "return traversal request:california-secretary-of-state-political-reform-division:Murray-PRD",
   "passed": true
  },
  {
   "detail": {
    "correction": "Added the three source-supported request-to-return edges already enumerated by the request.",
    "retested_at": "2026-11-16T08:51:02.381Z",
    "returns": 3
   },
   "name": "return traversal request:california-secretary-of-state-political-reform-division:PX-16",
   "passed": true
  },
  {
   "detail": {
    "returns": 1
   },
   "name": "return traversal request:napa-county:26-1541",
   "passed": true
  },
  {
   "detail": {
    "returns": 1
   },
   "name": "return traversal request:napa-county:26-1544",
   "passed": true
  },
  {
   "detail": {
    "returns": 25
   },
   "name": "return traversal request:napa-county:26-1547",
   "passed": true
  },
  {
   "detail": {
    "returns": 3
   },
   "name": "return traversal request:napa-county:26-1556",
   "passed": true
  },
  {
   "detail": {
    "returns": 24
   },
   "name": "return traversal request:napa-county:26-1578",
   "passed": true
  },
  {
   "detail": {
    "returns": 1
   },
   "name": "return traversal request:napa-county:26-1607",
   "passed": true
  },
  {
   "detail": {
    "returns": 16
   },
   "name": "return traversal request:upper-valley-waste-management-agency:PX-01",
   "passed": true
  },
  {
   "name": "return traverses back to same request",
   "passed": true
  },
  {
   "name": "four owner instructions retained",
   "passed": true
  },
  {
   "name": "self explaining contract includes operation examples",
   "passed": true
  },
  {
   "name": "all six complete plain text views documented",
   "passed": true
  },
  {
   "name": "agency duplicate crosswalk retained",
   "passed": true
  },
  {
   "name": "inconsistent agency scope remains explicit",
   "passed": true
  },
  {
   "detail": {
    "bytes": 2379055,
    "footer": "EXPORT COMPLETE: objects=391 relationships=1815 dataset=ccd6f8a574d25eac3508175df8a97529f43bc62a0a059fe8f4009c98c019dec4 live_revision=768",
    "objects": 391
   },
   "name": "requests complete plain text",
   "passed": true
  },
  {
   "name": "request plain text contains every request",
   "passed": true
  },
  {
   "detail": {
    "bytes": 111573,
    "footer": "EXPORT COMPLETE: objects=6 relationships=17 dataset=ccd6f8a574d25eac3508175df8a97529f43bc62a0a059fe8f4009c98c019dec4 live_revision=769",
    "objects": 6
   },
   "name": "owner_requests complete plain text",
   "passed": true
  },
  {
   "name": "owner plain text contains literal requests",
   "passed": true
  },
  {
   "name": "95 canonical facts have reconciliation dispositions",
   "passed": true
  },
  {
   "name": "15 narrative articles remain reconciled",
   "passed": true
  },
  {
   "name": "all 14 OCR objects resolve with canonical content hashes",
   "passed": true
  },
  {
   "name": "94 OCR pages retain page-level outcomes",
   "passed": true
  },
  {
   "detail": {
    "content_id": "sha256:03183144f93604ec7edad91b312fc0f70bcd00ed0d56be1752180acf69d832a5",
    "query_word": "PERFORMANCE"
   },
   "name": "word query finds OCR text",
   "passed": true
  },
  {
   "name": "public reads do not expose private extracted text",
   "passed": true
  },
  {
   "detail": {
    "native_extractions": 28,
    "ocr_documents": 14,
    "ocr_failed_pages": 2
   },
   "name": "all 42 new returns have source text references",
   "passed": true
  },
  {
   "name": "all 21 native states match owning API receipts",
   "passed": true
  },
  {
   "name": "source event dates separate from actual verification timestamps",
   "passed": true
  },
  {
   "detail": {
    "pages": 4,
    "revision": "ccd6f8a574d25eac3508175df8a97529f43bc62a0a059fe8f4009c98c019dec4:850"
   },
   "name": "request pagination returns 145 unique IDs at one revision",
   "passed": true
  },
  {
   "detail": {
    "checked": 42,
    "flagged_ids": []
   },
   "name": "new return metadata contains no access-bearing URL",
   "passed": true
  }
 ]
}
```

- **runtime_sha256**: 2a726c0de41c751c7fa3bf16b81c3d6deefc658e6f629f4c02f6de2866ad2f2d
- **scope**: The available Pedroza/Murray corpus, the four owner instructions in this chat, the inventoried agency requests, and their linked returns. This is not a claim to include inaccessible source volumes or every unobserved request or response.
- **snapshot_note**: Export hashes identify the recorded completed streams at their listed revisions and timestamps. Adding these verification receipts changes metadata in subsequent exports; the hash is not a promise that a later dynamically generated stream has identical bytes.
- **text_extraction**: 

```json
{
 "accuracy": "Machine extraction is searchable evidence representation, not manual verification or a promotion of extracted statements to facts. Original bytes remain separately retained.",
 "native_documents": 28,
 "ocr_documents": 14,
 "ocr_failed_pages": [
  {
   "document_id": "document:nextrequest:napa-county:74101534",
   "page": 13
  },
  {
   "document_id": "document:nextrequest:napa-county:74101534",
   "page": 14
  }
 ],
 "ocr_pages": 94
}
```

- **timezone**: America/Los_Angeles
- **verification_status**: Passed for the available corpus and stated access boundaries.
- **verified_at**: 2026-11-16T09:10:33.522Z
- **visibility**: public

## Links out (this → other)

**receipt_for_task** (4)

- [Build the canonical Pedroza object graph and execution contracts](../../task/task-pedroza-owner-request-graph-592af864.md) `task:pedroza-owner-request:graph`
- [Deliver complete plain text and reconcile canonical facts with the site](../../task/task-pedroza-owner-request-plain-and-reconciliation-81e361b8.md) `task:pedroza-owner-request:plain-and-reconciliation`
- [Make requests, statuses and returns independently queryable](../../task/task-pedroza-owner-request-requests-9f7cfdc5.md) `task:pedroza-owner-request:requests`
- [Explain the graph through its own objects, requests and results](../../task/task-pedroza-owner-request-self-explanation-a316d362.md) `task:pedroza-owner-request:self-explanation`


## Links in (other → this)

**about** (1)

- [Pedroza requests, statuses, returns and object graph explanation](../52/document-pedroza-request-register-2026-11-15-52c04556.md) `document:pedroza-request-register-2026-11-15`


## Edit history

- 2026-11-16T09:04:01.636Z edit: Record actual task completions through REST and scoped MCP and resolve their result references.
- 2026-11-16T09:10:33.746Z edit: Attach the executed restart and complete public export receipts; close final verification checks.
