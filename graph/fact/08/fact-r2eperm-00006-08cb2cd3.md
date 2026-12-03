# calag_site_latest_record

`fact:R2EPERM-00006` · type `fact` · [JSON](fact-r2eperm-00006-08cb2cd3.json)

## Record

- **id**: fact:R2EPERM-00006
- **type**: fact
- **name**: calag_site_latest_record
- **text**: 

```
site 2C-1 WATSON; permit 2800045; permittee OAK KNOLL FARMING CORPORATION; permit_yr 2024; status Revised; version 6; effective 2024-05-13; expiry 2024-12-31; reported size 35 ACRES; geometry calc_acres 35.27943767; crop GRAPE, WINE; location EAST END OF WATSON LANE; permit_num_site_id 28000452C-1; pk_permit 1212880; pk_site_id 13207186; version rows in service for this site: 18
```

- **quote**: 

```
site 2C-1 WATSON; permit 2800045; permittee OAK KNOLL FARMING CORPORATION; permit_yr 2024; status Revised; version 6; effective 2024-05-13; expiry 2024-12-31; reported size 35 ACRES; geometry calc_acres 35.27943767; crop GRAPE, WINE; location EAST END OF WATSON LANE; permit_num_site_id 28000452C-1; pk_permit 1212880; pk_site_id 13207186; version rows in service for this site: 18
```

- **src**: https://gis.napacounty.gov/arcgis/rest/services/Hosted/CalAgPermits_Field_Boundaries/FeatureServer/0 | query?where=permit_number='2800045' AND site_id='2C-1' (latest of 18 version rows, live fetch 2026-11-16)
- **evidence_status**: RECORD
- **observed_at**: 2024-05-13
- **predicate**: calag_site_latest_record
- **provenance**: 

```json
[
 {
  "locator": "facts.jsonl:12654",
  "source_id": "document:napa-working-graph:2026-11-18:bf4d4b449b7a2f09",
  "source_sha256": "62a33402fec112c03f67ee1f371b280b7a8ffd9912bd9218517bd2229be00ce0"
 }
]
```

- **subject**: site:2C-1-WATSON
- **visibility**: public

- **value**: 

```json
{
 "date": "2024-05-13",
 "grade": "RECORD",
 "id": "R2EPERM-00006",
 "object": "site 2C-1 WATSON; permit 2800045; permittee OAK KNOLL FARMING CORPORATION; permit_yr 2024; status Revised; version 6; effective 2024-05-13; expiry 2024-12-31; reported size 35 ACRES; geometry calc_acres 35.27943767; crop GRAPE, WINE; location EAST END OF WATSON LANE; permit_num_site_id 28000452C-1; pk_permit 1212880; pk_site_id 13207186; version rows in service for this site: 18",
 "predicate": "calag_site_latest_record",
 "source": "https://gis.napacounty.gov/arcgis/rest/services/Hosted/CalAgPermits_Field_Boundaries/FeatureServer/0 | query?where=permit_number='2800045' AND site_id='2C-1' (latest of 18 version rows, live fetch 2026-11-16)",
 "subject": "site:2C-1-WATSON"
}
```


## Links out (this → other)

**about** (1)

- [site:2C-1-WATSON](../../site/site-2c-1-watson-0d34a937.md) `site:2C-1-WATSON`

