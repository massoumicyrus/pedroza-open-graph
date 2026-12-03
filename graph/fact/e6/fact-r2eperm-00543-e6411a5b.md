# calag_site_latest_record

`fact:R2EPERM-00543` · type `fact` · [JSON](fact-r2eperm-00543-e6411a5b.json)

## Record

- **id**: fact:R2EPERM-00543
- **type**: fact
- **name**: calag_site_latest_record
- **text**: 

```
site 10D-1 GARCIA; permit 2800981; permittee MICHAEL WOLF VINEYARD SER.; permit_yr 2023; status Revised; version 4; effective 2023-09-01; expiry 2023-12-31; reported size 2 ACRES; geometry calc_acres 1.59847717; crop GRAPE, WINE; location 600 BLOCK OF LINDA TERRACE FALLS; permit_num_site_id 280098110D-1; pk_permit 1178205; pk_site_id 12630216; version rows in service for this site: 4
```

- **quote**: 

```
site 10D-1 GARCIA; permit 2800981; permittee MICHAEL WOLF VINEYARD SER.; permit_yr 2023; status Revised; version 4; effective 2023-09-01; expiry 2023-12-31; reported size 2 ACRES; geometry calc_acres 1.59847717; crop GRAPE, WINE; location 600 BLOCK OF LINDA TERRACE FALLS; permit_num_site_id 280098110D-1; pk_permit 1178205; pk_site_id 12630216; version rows in service for this site: 4
```

- **src**: https://gis.napacounty.gov/arcgis/rest/services/Hosted/CalAgPermits_Field_Boundaries/FeatureServer/0 | query?where=permit_number='2800981' AND site_id='10D-1' (latest of 4 version rows, live fetch 2026-11-16)
- **evidence_status**: RECORD
- **observed_at**: 2023-09-01
- **predicate**: calag_site_latest_record
- **provenance**: 

```json
[
 {
  "locator": "facts.jsonl:13191",
  "source_id": "document:napa-working-graph:2026-11-18:bf4d4b449b7a2f09",
  "source_sha256": "62a33402fec112c03f67ee1f371b280b7a8ffd9912bd9218517bd2229be00ce0"
 }
]
```

- **subject**: site:10D-1-GARCIA
- **visibility**: public

- **value**: 

```json
{
 "date": "2023-09-01",
 "grade": "RECORD",
 "id": "R2EPERM-00543",
 "object": "site 10D-1 GARCIA; permit 2800981; permittee MICHAEL WOLF VINEYARD SER.; permit_yr 2023; status Revised; version 4; effective 2023-09-01; expiry 2023-12-31; reported size 2 ACRES; geometry calc_acres 1.59847717; crop GRAPE, WINE; location 600 BLOCK OF LINDA TERRACE FALLS; permit_num_site_id 280098110D-1; pk_permit 1178205; pk_site_id 12630216; version rows in service for this site: 4",
 "predicate": "calag_site_latest_record",
 "source": "https://gis.napacounty.gov/arcgis/rest/services/Hosted/CalAgPermits_Field_Boundaries/FeatureServer/0 | query?where=permit_number='2800981' AND site_id='10D-1' (latest of 4 version rows, live fetch 2026-11-16)",
 "subject": "site:10D-1-GARCIA"
}
```


## Links out (this → other)

**about** (1)

- [site:10D-1-GARCIA](../../site/site-10d-1-garcia-dad3c931.md) `site:10D-1-GARCIA`

