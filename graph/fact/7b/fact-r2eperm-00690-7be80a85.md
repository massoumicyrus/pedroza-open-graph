# calag_site_latest_record

`fact:R2EPERM-00690` · type `fact` · [JSON](fact-r2eperm-00690-7be80a85.json)

## Record

- **id**: fact:R2EPERM-00690
- **type**: fact
- **name**: calag_site_latest_record
- **text**: 

```
site 10F-1 RANCH 8; permit 2801423; permittee NAPA SELECT VINEYARD SERVICES INC.; permit_yr 2026; status Issued; version 4; effective 2026-12-30; expiry 2026-12-31; reported size 40 ACRES; geometry calc_acres 39.31256003; crop GRAPE, WINE; location 3322 CHILES POPE VALLEY RD; permit_num_site_id 280142310F-1; pk_permit 1302754; pk_site_id 14800051; version rows in service for this site: 23
```

- **quote**: 

```
site 10F-1 RANCH 8; permit 2801423; permittee NAPA SELECT VINEYARD SERVICES INC.; permit_yr 2026; status Issued; version 4; effective 2026-12-30; expiry 2026-12-31; reported size 40 ACRES; geometry calc_acres 39.31256003; crop GRAPE, WINE; location 3322 CHILES POPE VALLEY RD; permit_num_site_id 280142310F-1; pk_permit 1302754; pk_site_id 14800051; version rows in service for this site: 23
```

- **src**: https://gis.napacounty.gov/arcgis/rest/services/Hosted/CalAgPermits_Field_Boundaries/FeatureServer/0 | query?where=permit_number='2801423' AND site_id='10F-1' (latest of 23 version rows, live fetch 2026-11-16)
- **evidence_status**: RECORD
- **observed_at**: 2026-12-30
- **predicate**: calag_site_latest_record
- **provenance**: 

```json
[
 {
  "locator": "facts.jsonl:13338",
  "source_id": "document:napa-working-graph:2026-11-18:bf4d4b449b7a2f09",
  "source_sha256": "62a33402fec112c03f67ee1f371b280b7a8ffd9912bd9218517bd2229be00ce0"
 }
]
```

- **subject**: site:10F-1-RANCH-8
- **visibility**: public

- **value**: 

```json
{
 "date": "2026-12-30",
 "grade": "RECORD",
 "id": "R2EPERM-00690",
 "object": "site 10F-1 RANCH 8; permit 2801423; permittee NAPA SELECT VINEYARD SERVICES INC.; permit_yr 2026; status Issued; version 4; effective 2026-12-30; expiry 2026-12-31; reported size 40 ACRES; geometry calc_acres 39.31256003; crop GRAPE, WINE; location 3322 CHILES POPE VALLEY RD; permit_num_site_id 280142310F-1; pk_permit 1302754; pk_site_id 14800051; version rows in service for this site: 23",
 "predicate": "calag_site_latest_record",
 "source": "https://gis.napacounty.gov/arcgis/rest/services/Hosted/CalAgPermits_Field_Boundaries/FeatureServer/0 | query?where=permit_number='2801423' AND site_id='10F-1' (latest of 23 version rows, live fetch 2026-11-16)",
 "subject": "site:10F-1-RANCH-8"
}
```


## Links out (this → other)

**about** (1)

- [site:10F-1-RANCH-8](../../site/site-10f-1-ranch-8-8ba09747.md) `site:10F-1-RANCH-8`

