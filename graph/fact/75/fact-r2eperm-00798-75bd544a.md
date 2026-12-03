# ecp_gis_layer_no_match

`fact:R2EPERM-00798` · type `fact` · [JSON](fact-r2eperm-00798-75bd544a.json)

## Record

- **id**: fact:R2EPERM-00798
- **type**: fact
- **name**: ecp_gis_layer_no_match
- **text**: Erosion_Control_Plans_public query on PermitNum and FILENUM returned 0 records for P12-00221 on 2026-11-16
- **quote**: Erosion_Control_Plans_public query on PermitNum and FILENUM returned 0 records for P12-00221 on 2026-11-16
- **src**: https://services1.arcgis.com/Ko5rxt00spOfjMqj/arcgis/rest/services/Erosion_Control_Plans_public/FeatureServer/0 | query?where=PermitNum LIKE '%P12-00221%' AND FILENUM variant (live fetch 2026-11-16, 0 records)
- **evidence_status**: RECORD
- **observed_at**: 
- **predicate**: ecp_gis_layer_no_match
- **provenance**: 

```json
[
 {
  "locator": "facts.jsonl:13446",
  "source_id": "document:napa-working-graph:2026-11-18:bf4d4b449b7a2f09",
  "source_sha256": "62a33402fec112c03f67ee1f371b280b7a8ffd9912bd9218517bd2229be00ce0"
 }
]
```

- **subject**: permit:P12-00221
- **visibility**: public

- **value**: 

```json
{
 "date": "",
 "grade": "RECORD",
 "id": "R2EPERM-00798",
 "object": "Erosion_Control_Plans_public query on PermitNum and FILENUM returned 0 records for P12-00221 on 2026-11-16",
 "predicate": "ecp_gis_layer_no_match",
 "source": "https://services1.arcgis.com/Ko5rxt00spOfjMqj/arcgis/rest/services/Erosion_Control_Plans_public/FeatureServer/0 | query?where=PermitNum LIKE '%P12-00221%' AND FILENUM variant (live fetch 2026-11-16, 0 records)",
 "subject": "permit:P12-00221"
}
```

