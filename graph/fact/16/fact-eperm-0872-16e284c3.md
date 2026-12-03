# live_service_record_count_check

`fact:EPERM-0872` · type `fact` · [JSON](fact-eperm-0872-16e284c3.json)

## Record

- **id**: fact:EPERM-0872
- **type**: fact
- **name**: live_service_record_count_check
- **text**: Erosion_Control_Plans_public live count for PermitNum=P06-01508 on 2026-11-16: 37 records
- **quote**: Erosion_Control_Plans_public live count for PermitNum=P06-01508 on 2026-11-16: 37 records
- **src**: https://services1.arcgis.com/Ko5rxt00spOfjMqj/arcgis/rest/services/Erosion_Control_Plans_public/FeatureServer/0/query?where=PermitNum='<num>'&returnCountOnly=true | Live query executed 2026-11-16 for this lane (public FeatureServer, no login)
- **evidence_status**: RECORD
- **observed_at**: 2026-11-16
- **predicate**: live_service_record_count_check
- **provenance**: 

```json
[
 {
  "locator": "facts.jsonl:8352",
  "source_id": "document:napa-working-graph:2026-11-18:bf4d4b449b7a2f09",
  "source_sha256": "62a33402fec112c03f67ee1f371b280b7a8ffd9912bd9218517bd2229be00ce0"
 }
]
```

- **subject**: ecp:P06-01508
- **visibility**: public

- **value**: 

```json
{
 "date": "2026-11-16",
 "grade": "RECORD",
 "id": "EPERM-0872",
 "object": "Erosion_Control_Plans_public live count for PermitNum=P06-01508 on 2026-11-16: 37 records",
 "predicate": "live_service_record_count_check",
 "source": "https://services1.arcgis.com/Ko5rxt00spOfjMqj/arcgis/rest/services/Erosion_Control_Plans_public/FeatureServer/0/query?where=PermitNum='<num>'&returnCountOnly=true | Live query executed 2026-11-16 for this lane (public FeatureServer, no login)",
 "subject": "ecp:P06-01508"
}
```

