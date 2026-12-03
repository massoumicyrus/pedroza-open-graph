# retrieval_status

`fact:L-F04` · type `fact` · [JSON](fact-l-f04-cca9b342.json)

## Record

- **id**: fact:L-F04
- **type**: fact
- **name**: retrieval_status
- **text**: 

```
UNRESOLVED — re-run 2026-11-11T02:38Z: lda.senate.gov API root and /api/v1/filings/?lobbyist_last_name=pedroza&filing_year=2024 both returned HTTP 503, body = Senate 'Site Under Maintenance' page ('WEBSITE TEMPORARILY UNAVAILABLE DUE TO MAINTENANCE', 4,869 bytes). Same failure as VM13's 2026-11-10 run. NOT a negative: no federal lobbying determination exists for Pedroza or any party.
```

- **quote**: 

```
UNRESOLVED — re-run 2026-11-11T02:38Z: lda.senate.gov API root and /api/v1/filings/?lobbyist_last_name=pedroza&filing_year=2024 both returned HTTP 503, body = Senate 'Site Under Maintenance' page ('WEBSITE TEMPORARILY UNAVAILABLE DUE TO MAINTENANCE', 4,869 bytes). Same failure as VM13's 2026-11-10 run. NOT a negative: no federal lobbying determination exists for Pedroza or any party.
```

- **src**: https://lda.senate.gov/api/v1/filings/?lobbyist_last_name=pedroza&filing_year=2024
- **evidence_status**: SOURCED
- **observed_at**: 2026-11-10
- **predicate**: retrieval_status
- **provenance**: 

```json
[
 {
  "locator": "facts.jsonl:29519",
  "source_id": "document:napa-working-graph:2026-11-18:bf4d4b449b7a2f09",
  "source_sha256": "62a33402fec112c03f67ee1f371b280b7a8ffd9912bd9218517bd2229be00ce0"
 }
]
```

- **subject**: registry:us-senate-lda
- **visibility**: public

- **value**: 

```json
{
 "date": "2026-11-10",
 "grade": "SOURCED",
 "id": "L-F04",
 "object": "UNRESOLVED — re-run 2026-11-11T02:38Z: lda.senate.gov API root and /api/v1/filings/?lobbyist_last_name=pedroza&filing_year=2024 both returned HTTP 503, body = Senate 'Site Under Maintenance' page ('WEBSITE TEMPORARILY UNAVAILABLE DUE TO MAINTENANCE', 4,869 bytes). Same failure as VM13's 2026-11-10 run. NOT a negative: no federal lobbying determination exists for Pedroza or any party.",
 "predicate": "retrieval_status",
 "source": "https://lda.senate.gov/api/v1/filings/?lobbyist_last_name=pedroza&filing_year=2024",
 "subject": "registry:us-senate-lda"
}
```

