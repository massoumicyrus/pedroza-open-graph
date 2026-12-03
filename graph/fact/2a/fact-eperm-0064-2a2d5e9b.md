# calag_permit_register_summary

`fact:EPERM-0064` · type `fact` · [JSON](fact-eperm-0064-2a2d5e9b.json)

## Record

- **id**: fact:EPERM-0064
- **type**: fact
- **name**: calag_permit_register_summary
- **text**: 

```
holder/operator: GASKINS VINEYARDS; sites: 7D-1 GASKINS VINEYARD @ 3187 SODA CANYON ROAD; Pass3 spatial (COMPUTED locally from CalAg mirror pages 0-19, objectid<=20000, per-site envelope parcels with outSR=102642): permit touches parcels of core CalAg permits (Atlas Peak/Soda Canyon cluster); CalAg records 4; years 2022-2025; latest status Issued eff 2025-01-01 exp 2025-12-31; size 32 ACRES; crop GRAPE, WINE
```

- **quote**: 

```
holder/operator: GASKINS VINEYARDS; sites: 7D-1 GASKINS VINEYARD @ 3187 SODA CANYON ROAD; Pass3 spatial (COMPUTED locally from CalAg mirror pages 0-19, objectid<=20000, per-site envelope parcels with outSR=102642): permit touches parcels of core CalAg permits (Atlas Peak/Soda Canyon cluster); CalAg records 4; years 2022-2025; latest status Issued eff 2025-01-01 exp 2025-12-31; size 32 ACRES; crop GRAPE, WINE
```

- **src**: R-PERMITS permits-register.tsv (S0978/S0980 service responses) | permits-register.tsv row permit/case no=2800887; pass found=3
- **evidence_status**: COMPUTED
- **observed_at**: 
- **predicate**: calag_permit_register_summary
- **provenance**: 

```json
[
 {
  "locator": "facts.jsonl:7544",
  "source_id": "document:napa-working-graph:2026-11-18:bf4d4b449b7a2f09",
  "source_sha256": "62a33402fec112c03f67ee1f371b280b7a8ffd9912bd9218517bd2229be00ce0"
 }
]
```

- **subject**: calag:2800887
- **visibility**: public

- **value**: 

```json
{
 "date": "",
 "grade": "COMPUTED",
 "id": "EPERM-0064",
 "object": "holder/operator: GASKINS VINEYARDS; sites: 7D-1 GASKINS VINEYARD @ 3187 SODA CANYON ROAD; Pass3 spatial (COMPUTED locally from CalAg mirror pages 0-19, objectid<=20000, per-site envelope parcels with outSR=102642): permit touches parcels of core CalAg permits (Atlas Peak/Soda Canyon cluster); CalAg records 4; years 2022-2025; latest status Issued eff 2025-01-01 exp 2025-12-31; size 32 ACRES; crop GRAPE, WINE",
 "predicate": "calag_permit_register_summary",
 "source": "R-PERMITS permits-register.tsv (S0978/S0980 service responses) | permits-register.tsv row permit/case no=2800887; pass found=3",
 "subject": "calag:2800887"
}
```

