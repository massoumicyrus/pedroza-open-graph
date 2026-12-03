# calag_permit_register_summary

`fact:EPERM-0004` · type `fact` · [JSON](fact-eperm-0004-ebfccf9b.json)

## Record

- **id**: fact:EPERM-0004
- **type**: fact
- **name**: calag_permit_register_summary
- **text**: 

```
holder/operator: VYBORNY VINEYARD MANAGEMENT; sites: 5B-1 RAFAEL @ 2227 DRY CREEK ROAD; 5C-3 ELLIOTT @ 3100 BIG RANCH ROAD; 6D-1 VOYAGER VINEYARDS @ 4090 SILVERADO TRAIL; 6D-2 NEVERBEND @ 5589 SILVERADO TRAIL; 7B-3 HOLMES @ 1327 DWYER LANE; 7B-4 HOLMES #2 @ HIGHWAY 128 AND DWYER LANE; 7C-1 MISSIMER @ 1425 YOUNTVILLE CROSS ROAD; 7C-2 GAME FARM @ 7327 SILVERADO TRAIL; Pass3 spatial (COMPUTED locally from CalAg mirror pages 0-19, objectid<=20000, per-site envelope parcels with outSR=102642): permit touches parcels of core CalAg permits (Atlas Peak/Soda Canyon cluster); CalAg records 40; years 2022-2025; latest status Revised eff 2025-01-01 exp 2025-12-31; size 25 ACRES; crop GRAPE, WINE; Williamson Act parcels intersecting: 5 (Williamson_Act_Parcels_Public query by asmt, 12-digit format)
```

- **quote**: 

```
holder/operator: VYBORNY VINEYARD MANAGEMENT; sites: 5B-1 RAFAEL @ 2227 DRY CREEK ROAD; 5C-3 ELLIOTT @ 3100 BIG RANCH ROAD; 6D-1 VOYAGER VINEYARDS @ 4090 SILVERADO TRAIL; 6D-2 NEVERBEND @ 5589 SILVERADO TRAIL; 7B-3 HOLMES @ 1327 DWYER LANE; 7B-4 HOLMES #2 @ HIGHWAY 128 AND DWYER LANE; 7C-1 MISSIMER @ 1425 YOUNTVILLE CROSS ROAD; 7C-2 GAME FARM @ 7327 SILVERADO TRAIL; Pass3 spatial (COMPUTED locally from CalAg mirror pages 0-19, objectid<=20000, per-site envelope parcels with outSR=102642): permit touches parcels of core CalAg permits (Atlas Peak/Soda Canyon cluster); CalAg records 40; years 2022-2025; latest status Revised eff 2025-01-01 exp 2025-12-31; size 25 ACRES; crop GRAPE, WINE; Williamson Act parcels intersecting: 5 (Williamson_Act_Parcels_Public query by asmt, 12-digit format)
```

- **src**: R-PERMITS permits-register.tsv (S0978/S0980 service responses) | permits-register.tsv row permit/case no=2800012; pass found=3
- **evidence_status**: COMPUTED
- **observed_at**: 
- **predicate**: calag_permit_register_summary
- **provenance**: 

```json
[
 {
  "locator": "facts.jsonl:7484",
  "source_id": "document:napa-working-graph:2026-11-18:bf4d4b449b7a2f09",
  "source_sha256": "62a33402fec112c03f67ee1f371b280b7a8ffd9912bd9218517bd2229be00ce0"
 }
]
```

- **subject**: calag:2800012
- **visibility**: public

- **value**: 

```json
{
 "date": "",
 "grade": "COMPUTED",
 "id": "EPERM-0004",
 "object": "holder/operator: VYBORNY VINEYARD MANAGEMENT; sites: 5B-1 RAFAEL @ 2227 DRY CREEK ROAD; 5C-3 ELLIOTT @ 3100 BIG RANCH ROAD; 6D-1 VOYAGER VINEYARDS @ 4090 SILVERADO TRAIL; 6D-2 NEVERBEND @ 5589 SILVERADO TRAIL; 7B-3 HOLMES @ 1327 DWYER LANE; 7B-4 HOLMES #2 @ HIGHWAY 128 AND DWYER LANE; 7C-1 MISSIMER @ 1425 YOUNTVILLE CROSS ROAD; 7C-2 GAME FARM @ 7327 SILVERADO TRAIL; Pass3 spatial (COMPUTED locally from CalAg mirror pages 0-19, objectid<=20000, per-site envelope parcels with outSR=102642): permit touches parcels of core CalAg permits (Atlas Peak/Soda Canyon cluster); CalAg records 40; years 2022-2025; latest status Revised eff 2025-01-01 exp 2025-12-31; size 25 ACRES; crop GRAPE, WINE; Williamson Act parcels intersecting: 5 (Williamson_Act_Parcels_Public query by asmt, 12-digit format)",
 "predicate": "calag_permit_register_summary",
 "source": "R-PERMITS permits-register.tsv (S0978/S0980 service responses) | permits-register.tsv row permit/case no=2800012; pass found=3",
 "subject": "calag:2800012"
}
```

