# ecp_gis_layer_records

`fact:R2EPERM-00803` · type `fact` · [JSON](fact-r2eperm-00803-f66367ba.json)

## Record

- **id**: fact:R2EPERM-00803
- **type**: fact
- **name**: ecp_gis_layer_records
- **text**: Erosion_Control_Plans_public records 23; records with Date_Apprv before Date_Apply: 23 (round-1 anomaly re-verified in the live layer 2026-11-16)
- **quote**: Erosion_Control_Plans_public records 23; records with Date_Apprv before Date_Apply: 23 (round-1 anomaly re-verified in the live layer 2026-11-16)
- **src**: https://services1.arcgis.com/Ko5rxt00spOfjMqj/arcgis/rest/services/Erosion_Control_Plans_public/FeatureServer/0 | query?where=PermitNum LIKE '%P19-00389%' (live fetch 2026-11-16)
- **evidence_status**: RECORD
- **observed_at**: 
- **predicate**: ecp_gis_layer_records
- **provenance**: 

```json
[
 {
  "locator": "facts.jsonl:13451",
  "source_id": "document:napa-working-graph:2026-11-18:bf4d4b449b7a2f09",
  "source_sha256": "62a33402fec112c03f67ee1f371b280b7a8ffd9912bd9218517bd2229be00ce0"
 }
]
```

- **subject**: permit:P19-00389
- **visibility**: public

- **value**: 

```json
{
 "date": "",
 "grade": "RECORD",
 "id": "R2EPERM-00803",
 "object": "Erosion_Control_Plans_public records 23; records with Date_Apprv before Date_Apply: 23 (round-1 anomaly re-verified in the live layer 2026-11-16)",
 "predicate": "ecp_gis_layer_records",
 "source": "https://services1.arcgis.com/Ko5rxt00spOfjMqj/arcgis/rest/services/Erosion_Control_Plans_public/FeatureServer/0 | query?where=PermitNum LIKE '%P19-00389%' (live fetch 2026-11-16)",
 "subject": "permit:P19-00389"
}
```

