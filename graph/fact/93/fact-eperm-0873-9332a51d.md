# live_service_record_count_check

`fact:EPERM-0873` · type `fact` · [JSON](fact-eperm-0873-9332a51d.json)

## Record

- **id**: fact:EPERM-0873
- **type**: fact
- **name**: live_service_record_count_check
- **text**: Erosion_Control_Plans_public live count for PermitNum=P11-00205 on 2026-11-16: 0 records
- **quote**: Erosion_Control_Plans_public live count for PermitNum=P11-00205 on 2026-11-16: 0 records
- **src**: https://services1.arcgis.com/Ko5rxt00spOfjMqj/arcgis/rest/services/Erosion_Control_Plans_public/FeatureServer/0/query?where=PermitNum='<num>'&returnCountOnly=true | Live query executed 2026-11-16 for this lane (public FeatureServer, no login)
- **evidence_status**: RECORD
- **observed_at**: 2026-11-16
- **predicate**: live_service_record_count_check
- **provenance**: 

```json
[
 {
  "locator": "facts.jsonl:8353",
  "source_id": "document:napa-working-graph:2026-11-18:bf4d4b449b7a2f09",
  "source_sha256": "62a33402fec112c03f67ee1f371b280b7a8ffd9912bd9218517bd2229be00ce0"
 }
]
```

- **subject**: ecp:P11-00205
- **visibility**: public

- **value**: 

```json
{
 "date": "2026-11-16",
 "grade": "RECORD",
 "id": "EPERM-0873",
 "object": "Erosion_Control_Plans_public live count for PermitNum=P11-00205 on 2026-11-16: 0 records",
 "predicate": "live_service_record_count_check",
 "source": "https://services1.arcgis.com/Ko5rxt00spOfjMqj/arcgis/rest/services/Erosion_Control_Plans_public/FeatureServer/0/query?where=PermitNum='<num>'&returnCountOnly=true | Live query executed 2026-11-16 for this lane (public FeatureServer, no login)",
 "subject": "ecp:P11-00205"
}
```

