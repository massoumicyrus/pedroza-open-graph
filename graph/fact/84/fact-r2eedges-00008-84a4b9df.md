# cross_lane_filing_production_join

`fact:R2EEDGES-00008` · type `fact` · [JSON](fact-r2eedges-00008-84a4b9df.json)

## Record

- **id**: fact:R2EEDGES-00008
- **type**: fact
- **name**: cross_lane_filing_production_join
- **text**: 

```
The records lane's landed production joins the money lane's committee objects: E-REQ records PX-16 as landed, with the released Form 410 PDFs held in the corpus for FPPC 1374964, 1454118 and 1459667 (production received 2026-11-13, 3 redacted PDFs / 9 Form 410s / 23 pages), and E-MNY carries 246 filed contribution facts for committee:1374964 and the treasurer and contribution records for committee:1454118. The shared FPPC numbers join the landed filing set to the money lane's committee records.
```

- **quote**: 

```
The records lane's landed production joins the money lane's committee objects: E-REQ records PX-16 as landed, with the released Form 410 PDFs held in the corpus for FPPC 1374964, 1454118 and 1459667 (production received 2026-11-13, 3 redacted PDFs / 9 Form 410s / 23 pages), and E-MNY carries 246 filed contribution facts for committee:1374964 and the treasurer and contribution records for committee:1454118. The shared FPPC numbers join the landed filing set to the money lane's committee records.
```

- **src**: 

```
enrichment-2026-11-16-r2/E-REQ/facts.tsv R2EREQ-00032; R2EREQ-00043 + enrichment-2026-11-16-r2/E-MNY/facts.tsv R2EMNY-00192 | E-REQ: watch manifest rows for PX-16 and sos-pedroza directory listing 2026-11-16 (1374964_Redacted.pdf); E-MNY: filed contribution lines for committee 1374964, portal-lines.tsv
```

- **evidence_status**: CONFIRMED
- **observed_at**: 2026-11-13
- **predicate**: cross_lane_filing_production_join
- **provenance**: 

```json
[
 {
  "locator": "facts.jsonl:10867",
  "source_id": "document:napa-working-graph:2026-11-18:bf4d4b449b7a2f09",
  "source_sha256": "62a33402fec112c03f67ee1f371b280b7a8ffd9912bd9218517bd2229be00ce0"
 }
]
```

- **subject**: committee:1374964
- **visibility**: public

- **value**: 

```json
{
 "date": "2026-11-13",
 "grade": "CONFIRMED",
 "id": "R2EEDGES-00008",
 "object": "The records lane's landed production joins the money lane's committee objects: E-REQ records PX-16 as landed, with the released Form 410 PDFs held in the corpus for FPPC 1374964, 1454118 and 1459667 (production received 2026-11-13, 3 redacted PDFs / 9 Form 410s / 23 pages), and E-MNY carries 246 filed contribution facts for committee:1374964 and the treasurer and contribution records for committee:1454118. The shared FPPC numbers join the landed filing set to the money lane's committee records.",
 "predicate": "cross_lane_filing_production_join",
 "source": "enrichment-2026-11-16-r2/E-REQ/facts.tsv R2EREQ-00032; R2EREQ-00043 + enrichment-2026-11-16-r2/E-MNY/facts.tsv R2EMNY-00192 | E-REQ: watch manifest rows for PX-16 and sos-pedroza directory listing 2026-11-16 (1374964_Redacted.pdf); E-MNY: filed contribution lines for committee 1374964, portal-lines.tsv",
 "subject": "committee:1374964"
}
```


## Links out (this → other)

**about** (1)

- [Friends of Alfredo Pedroza for Supervisor (FPPC 1374964)](../../committee/committee-1374964-8bb971be.md) `committee:1374964`

