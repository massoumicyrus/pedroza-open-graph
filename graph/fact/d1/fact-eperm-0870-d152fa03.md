# live_service_record_count_check

`fact:EPERM-0870` · type `fact` · [JSON](fact-eperm-0870-d152fa03.json)

## Record

- **id**: fact:EPERM-0870
- **type**: fact
- **name**: live_service_record_count_check
- **text**: CalAgPermits_Field_Boundaries live count for permit_number=2800501 on 2026-11-16: 1737 records - identical to the count in the saved corpus records for this permit
- **quote**: CalAgPermits_Field_Boundaries live count for permit_number=2800501 on 2026-11-16: 1737 records - identical to the count in the saved corpus records for this permit
- **src**: https://gis.napacounty.gov/arcgis/rest/services/Hosted/CalAgPermits_Field_Boundaries/FeatureServer/0/query?where=permit_number='<num>'&returnCountOnly=true | Live query executed 2026-11-16 for this lane (public FeatureServer, no login)
- **evidence_status**: RECORD
- **observed_at**: 2026-11-16
- **predicate**: live_service_record_count_check
- **provenance**: 

```json
[
 {
  "locator": "facts.jsonl:8350",
  "source_id": "document:napa-working-graph:2026-11-18:bf4d4b449b7a2f09",
  "source_sha256": "62a33402fec112c03f67ee1f371b280b7a8ffd9912bd9218517bd2229be00ce0"
 }
]
```

- **subject**: calag:2800501
- **visibility**: public

- **value**: 

```json
{
 "date": "2026-11-16",
 "grade": "RECORD",
 "id": "EPERM-0870",
 "object": "CalAgPermits_Field_Boundaries live count for permit_number=2800501 on 2026-11-16: 1737 records - identical to the count in the saved corpus records for this permit",
 "predicate": "live_service_record_count_check",
 "source": "https://gis.napacounty.gov/arcgis/rest/services/Hosted/CalAgPermits_Field_Boundaries/FeatureServer/0/query?where=permit_number='<num>'&returnCountOnly=true | Live query executed 2026-11-16 for this lane (public FeatureServer, no login)",
 "subject": "calag:2800501"
}
```

