# calag_permit_register_summary

`fact:EPERM-0046` · type `fact` · [JSON](fact-eperm-0046-25f4e12d.json)

## Record

- **id**: fact:EPERM-0046
- **type**: fact
- **name**: calag_permit_register_summary
- **text**: 

```
holder/operator: BREMER FAMILY WINERY; sites: 10D-1 BREMER 881 D P R @ 881 DEER PARK ROAD; 10D-2 LAS POSADAS VINEYARD @ 830 LAS POSADAS ROAD; 10D-3 BREMER 975 D P R @ 975 DEER PARK ROAD; 10E-1 LAS POSADAS VINEYARD @ 700 LOS POSADAS RD; 11D-1 SEEK VINEYARDS @ 545 HOWELL MOUNTAIN; Pass3 spatial (COMPUTED locally from CalAg mirror pages 0-19, objectid<=20000, per-site envelope parcels with outSR=102642): permit touches parcels of core CalAg permits (Atlas Peak/Soda Canyon cluster); CalAg records 18; years 2022-2024; latest status Issued eff 2024-01-01 exp 2024-12-31; size 6 ACRES; crop GRAPE, WINE; Williamson Act parcels intersecting: 2 (Williamson_Act_Parcels_Public query by asmt, 12-digit format)
```

- **quote**: 

```
holder/operator: BREMER FAMILY WINERY; sites: 10D-1 BREMER 881 D P R @ 881 DEER PARK ROAD; 10D-2 LAS POSADAS VINEYARD @ 830 LAS POSADAS ROAD; 10D-3 BREMER 975 D P R @ 975 DEER PARK ROAD; 10E-1 LAS POSADAS VINEYARD @ 700 LOS POSADAS RD; 11D-1 SEEK VINEYARDS @ 545 HOWELL MOUNTAIN; Pass3 spatial (COMPUTED locally from CalAg mirror pages 0-19, objectid<=20000, per-site envelope parcels with outSR=102642): permit touches parcels of core CalAg permits (Atlas Peak/Soda Canyon cluster); CalAg records 18; years 2022-2024; latest status Issued eff 2024-01-01 exp 2024-12-31; size 6 ACRES; crop GRAPE, WINE; Williamson Act parcels intersecting: 2 (Williamson_Act_Parcels_Public query by asmt, 12-digit format)
```

- **src**: R-PERMITS permits-register.tsv (S0978/S0980 service responses) | permits-register.tsv row permit/case no=2800514; pass found=3
- **evidence_status**: COMPUTED
- **observed_at**: 
- **predicate**: calag_permit_register_summary
- **provenance**: 

```json
[
 {
  "locator": "facts.jsonl:7526",
  "source_id": "document:napa-working-graph:2026-11-18:bf4d4b449b7a2f09",
  "source_sha256": "62a33402fec112c03f67ee1f371b280b7a8ffd9912bd9218517bd2229be00ce0"
 }
]
```

- **subject**: calag:2800514
- **visibility**: public

- **value**: 

```json
{
 "date": "",
 "grade": "COMPUTED",
 "id": "EPERM-0046",
 "object": "holder/operator: BREMER FAMILY WINERY; sites: 10D-1 BREMER 881 D P R @ 881 DEER PARK ROAD; 10D-2 LAS POSADAS VINEYARD @ 830 LAS POSADAS ROAD; 10D-3 BREMER 975 D P R @ 975 DEER PARK ROAD; 10E-1 LAS POSADAS VINEYARD @ 700 LOS POSADAS RD; 11D-1 SEEK VINEYARDS @ 545 HOWELL MOUNTAIN; Pass3 spatial (COMPUTED locally from CalAg mirror pages 0-19, objectid<=20000, per-site envelope parcels with outSR=102642): permit touches parcels of core CalAg permits (Atlas Peak/Soda Canyon cluster); CalAg records 18; years 2022-2024; latest status Issued eff 2024-01-01 exp 2024-12-31; size 6 ACRES; crop GRAPE, WINE; Williamson Act parcels intersecting: 2 (Williamson_Act_Parcels_Public query by asmt, 12-digit format)",
 "predicate": "calag_permit_register_summary",
 "source": "R-PERMITS permits-register.tsv (S0978/S0980 service responses) | permits-register.tsv row permit/case no=2800514; pass found=3",
 "subject": "calag:2800514"
}
```

