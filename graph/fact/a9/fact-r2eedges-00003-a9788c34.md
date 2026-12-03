# cross_lane_agriculture_polygon_join

`fact:R2EEDGES-00003` · type `fact` · [JSON](fact-r2eedges-00003-a9788c34.json)

## Record

- **id**: fact:R2EEDGES-00003
- **type**: fact
- **name**: cross_lane_agriculture_polygon_join
- **text**: 

```
The Agriculture_Public polygon OBJECTID 75962 joins the land and permit lanes for APN 032-160-084: E-LAND records OBJECTID 75962 as the one Agriculture_Public polygon intersecting the drawn parcel boundary, with 16.32 intersect acres and a 2024 vineyard classification of 16.32 acres; E-PERM records the same OBJECTID 75962 directly, with ACRES 16.61350960793549 and YEAR 2024. The shared OBJECTID is the join key.
```

- **quote**: 

```
The Agriculture_Public polygon OBJECTID 75962 joins the land and permit lanes for APN 032-160-084: E-LAND records OBJECTID 75962 as the one Agriculture_Public polygon intersecting the drawn parcel boundary, with 16.32 intersect acres and a 2024 vineyard classification of 16.32 acres; E-PERM records the same OBJECTID 75962 directly, with ACRES 16.61350960793549 and YEAR 2024. The shared OBJECTID is the join key.
```

- **src**: enrichment-2026-11-16-r2/E-LAND/facts.tsv R2ELAND-00151; R2ELAND-00152 + enrichment-2026-11-16-r2/E-PERM/facts.tsv R2EPERM-00806 | E-LAND: Agriculture_Public live spatial query 2026-11-16, OBJECTIDs: 75962; E-PERM: Agriculture_Public query?where=OBJECTID=75962, live fetch 2026-11-16
- **evidence_status**: RECORD
- **observed_at**: 2024
- **predicate**: cross_lane_agriculture_polygon_join
- **provenance**: 

```json
[
 {
  "locator": "facts.jsonl:10862",
  "source_id": "document:napa-working-graph:2026-11-18:bf4d4b449b7a2f09",
  "source_sha256": "62a33402fec112c03f67ee1f371b280b7a8ffd9912bd9218517bd2229be00ce0"
 }
]
```

- **subject**: parcel:032-160-084
- **visibility**: public

- **value**: 

```json
{
 "date": "2024",
 "grade": "RECORD",
 "id": "R2EEDGES-00003",
 "object": "The Agriculture_Public polygon OBJECTID 75962 joins the land and permit lanes for APN 032-160-084: E-LAND records OBJECTID 75962 as the one Agriculture_Public polygon intersecting the drawn parcel boundary, with 16.32 intersect acres and a 2024 vineyard classification of 16.32 acres; E-PERM records the same OBJECTID 75962 directly, with ACRES 16.61350960793549 and YEAR 2024. The shared OBJECTID is the join key.",
 "predicate": "cross_lane_agriculture_polygon_join",
 "source": "enrichment-2026-11-16-r2/E-LAND/facts.tsv R2ELAND-00151; R2ELAND-00152 + enrichment-2026-11-16-r2/E-PERM/facts.tsv R2EPERM-00806 | E-LAND: Agriculture_Public live spatial query 2026-11-16, OBJECTIDs: 75962; E-PERM: Agriculture_Public query?where=OBJECTID=75962, live fetch 2026-11-16",
 "subject": "parcel:032-160-084"
}
```


## Links out (this → other)

**about** (1)

- [APN 032-160-084](../../parcel/parcel-032-160-084-8e2a88d3.md) `parcel:032-160-084`

