# calag_permit_register_summary

`fact:EPERM-0069` · type `fact` · [JSON](fact-eperm-0069-64d8213f.json)

## Record

- **id**: fact:EPERM-0069
- **type**: fact
- **name**: calag_permit_register_summary
- **text**: 

```
holder/operator: TURNBULL WINERY; sites: 11A-1 BLOSSOM CREEK @ 3475 HIGHWAY 128; 7B-1 TURNBULL WINERY @ 8210 ST HELENA HWY; 8D-1 WEITZ VINEYARD @ 7770 SILVERADO TRAIL; 8D-2 FORTUNA VINEYARDS @ 7825 SILVERADO TRAIL; Pass3 spatial (COMPUTED locally from CalAg mirror pages 0-19, objectid<=20000, per-site envelope parcels with outSR=102642): permit touches parcels of core CalAg permits (Atlas Peak/Soda Canyon cluster); CalAg records 12; years 2022-2024; latest status Issued eff 2024-01-01 exp 2024-12-31; size 54 ACRES; crop GRAPE, WINE; Williamson Act parcels intersecting: 5 (Williamson_Act_Parcels_Public query by asmt, 12-digit format)
```

- **quote**: 

```
holder/operator: TURNBULL WINERY; sites: 11A-1 BLOSSOM CREEK @ 3475 HIGHWAY 128; 7B-1 TURNBULL WINERY @ 8210 ST HELENA HWY; 8D-1 WEITZ VINEYARD @ 7770 SILVERADO TRAIL; 8D-2 FORTUNA VINEYARDS @ 7825 SILVERADO TRAIL; Pass3 spatial (COMPUTED locally from CalAg mirror pages 0-19, objectid<=20000, per-site envelope parcels with outSR=102642): permit touches parcels of core CalAg permits (Atlas Peak/Soda Canyon cluster); CalAg records 12; years 2022-2024; latest status Issued eff 2024-01-01 exp 2024-12-31; size 54 ACRES; crop GRAPE, WINE; Williamson Act parcels intersecting: 5 (Williamson_Act_Parcels_Public query by asmt, 12-digit format)
```

- **src**: R-PERMITS permits-register.tsv (S0978/S0980 service responses) | permits-register.tsv row permit/case no=2800982; pass found=3
- **evidence_status**: COMPUTED
- **observed_at**: 
- **predicate**: calag_permit_register_summary
- **provenance**: 

```json
[
 {
  "locator": "facts.jsonl:7549",
  "source_id": "document:napa-working-graph:2026-11-18:bf4d4b449b7a2f09",
  "source_sha256": "62a33402fec112c03f67ee1f371b280b7a8ffd9912bd9218517bd2229be00ce0"
 }
]
```

- **subject**: calag:2800982
- **visibility**: public

- **value**: 

```json
{
 "date": "",
 "grade": "COMPUTED",
 "id": "EPERM-0069",
 "object": "holder/operator: TURNBULL WINERY; sites: 11A-1 BLOSSOM CREEK @ 3475 HIGHWAY 128; 7B-1 TURNBULL WINERY @ 8210 ST HELENA HWY; 8D-1 WEITZ VINEYARD @ 7770 SILVERADO TRAIL; 8D-2 FORTUNA VINEYARDS @ 7825 SILVERADO TRAIL; Pass3 spatial (COMPUTED locally from CalAg mirror pages 0-19, objectid<=20000, per-site envelope parcels with outSR=102642): permit touches parcels of core CalAg permits (Atlas Peak/Soda Canyon cluster); CalAg records 12; years 2022-2024; latest status Issued eff 2024-01-01 exp 2024-12-31; size 54 ACRES; crop GRAPE, WINE; Williamson Act parcels intersecting: 5 (Williamson_Act_Parcels_Public query by asmt, 12-digit format)",
 "predicate": "calag_permit_register_summary",
 "source": "R-PERMITS permits-register.tsv (S0978/S0980 service responses) | permits-register.tsv row permit/case no=2800982; pass found=3",
 "subject": "calag:2800982"
}
```

