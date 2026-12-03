# ecp_gis_absence

`fact:EPERM-0420` · type `fact` · [JSON](fact-eperm-0420-060db9ab.json)

## Record

- **id**: fact:EPERM-0420
- **type**: fact
- **name**: ecp_gis_absence
- **text**: 

```
OPEN — Agriculture_Public YEAR_ history (RECORD, verified live 2026-11-14, raw ag_oids_68951_68960_75962_live.json): OID 68951 and OID 68960 both read YEAR_1993 'Vineyard' -> YEAR_2002 'Fallow' -> YEAR_2005 'Fallow' -> YEAR_2007 'Vineyard' -> 'Vineyard' at every later epoch (2010/2014/2016/2018/2021/2022/2024). The core ground therefore carries TWO plantings: one in place by 1993, and one in place by 2007 after the 2002-2005 fallow. The pre-1993 planting's authority (ECP / grading permit / exemption) is NOT FOUND in any searched set — every candidate instrument predates the searched sets; the settling source is the PBES file / historical permit index (see private-route.tsv row PBES-PRE1993-PLANTING-AUTHORITY). CONTRADICTION PRESERVED, NOT HARMONIZED: Mitchell Klug, Premier Pacific vineyard manager, described Circle S as 'pristine' for 'its history (having never had grapes planted on it)' (Appellation America, 'Atlas Peak - 3 Faces', ~2007; corpus fact PD-021, grade DOCUMENTED contemporary trade-press interview) — that claim is CONTRADICTED by the county Agriculture_Public layer (RECORD) for the -013/-022 polygons, which show vineyard in 1993, before Premier Pacific. Both statements are carried as-is, graded, in computed/pre1993_planting_authority.json
```

- **quote**: 

```
OPEN — Agriculture_Public YEAR_ history (RECORD, verified live 2026-11-14, raw ag_oids_68951_68960_75962_live.json): OID 68951 and OID 68960 both read YEAR_1993 'Vineyard' -> YEAR_2002 'Fallow' -> YEAR_2005 'Fallow' -> YEAR_2007 'Vineyard' -> 'Vineyard' at every later epoch (2010/2014/2016/2018/2021/2022/2024). The core ground therefore carries TWO plantings: one in place by 1993, and one in place by 2007 after the 2002-2005 fallow. The pre-1993 planting's authority (ECP / grading permit / exemption) is NOT FOUND in any searched set — every candidate instrument predates the searched sets; the settling source is the PBES file / historical permit index (see private-route.tsv row PBES-PRE1993-PLANTING-AUTHORITY). CONTRADICTION PRESERVED, NOT HARMONIZED: Mitchell Klug, Premier Pacific vineyard manager, described Circle S as 'pristine' for 'its history (having never had grapes planted on it)' (Appellation America, 'Atlas Peak - 3 Faces', ~2007; corpus fact PD-021, grade DOCUMENTED contemporary trade-press interview) — that claim is CONTRADICTED by the county Agriculture_Public layer (RECORD) for the -013/-022 polygons, which show vineyard in 1993, before Premier Pacific. Both statements are carried as-is, graded, in computed/pre1993_planting_authority.json
```

- **src**: https://services1.arcgis.com/Ko5rxt00spOfjMqj/arcgis/rest/services/Erosion_Control_Plans_public/FeatureServer/0 | permits-register.tsv row permit/case no=PRE-1993-PLANTING-AUTHORITY (OPEN ITEM — not a permit number); pass found=addition 2026-11-14
- **evidence_status**: RECORD
- **observed_at**: 
- **predicate**: ecp_gis_absence
- **provenance**: 

```json
[
 {
  "locator": "facts.jsonl:7900",
  "source_id": "document:napa-working-graph:2026-11-18:bf4d4b449b7a2f09",
  "source_sha256": "62a33402fec112c03f67ee1f371b280b7a8ffd9912bd9218517bd2229be00ce0"
 }
]
```

- **subject**: pcode:PRE-1993-PLANTING-AUTHORITY (OPEN ITEM — not a permit number)
- **visibility**: public

- **value**: 

```json
{
 "date": "",
 "grade": "RECORD",
 "id": "EPERM-0420",
 "object": "OPEN — Agriculture_Public YEAR_ history (RECORD, verified live 2026-11-14, raw ag_oids_68951_68960_75962_live.json): OID 68951 and OID 68960 both read YEAR_1993 'Vineyard' -> YEAR_2002 'Fallow' -> YEAR_2005 'Fallow' -> YEAR_2007 'Vineyard' -> 'Vineyard' at every later epoch (2010/2014/2016/2018/2021/2022/2024). The core ground therefore carries TWO plantings: one in place by 1993, and one in place by 2007 after the 2002-2005 fallow. The pre-1993 planting's authority (ECP / grading permit / exemption) is NOT FOUND in any searched set — every candidate instrument predates the searched sets; the settling source is the PBES file / historical permit index (see private-route.tsv row PBES-PRE1993-PLANTING-AUTHORITY). CONTRADICTION PRESERVED, NOT HARMONIZED: Mitchell Klug, Premier Pacific vineyard manager, described Circle S as 'pristine' for 'its history (having never had grapes planted on it)' (Appellation America, 'Atlas Peak - 3 Faces', ~2007; corpus fact PD-021, grade DOCUMENTED contemporary trade-press interview) — that claim is CONTRADICTED by the county Agriculture_Public layer (RECORD) for the -013/-022 polygons, which show vineyard in 1993, before Premier Pacific. Both statements are carried as-is, graded, in computed/pre1993_planting_authority.json",
 "predicate": "ecp_gis_absence",
 "source": "https://services1.arcgis.com/Ko5rxt00spOfjMqj/arcgis/rest/services/Erosion_Control_Plans_public/FeatureServer/0 | permits-register.tsv row permit/case no=PRE-1993-PLANTING-AUTHORITY (OPEN ITEM — not a permit number); pass found=addition 2026-11-14",
 "subject": "pcode:PRE-1993-PLANTING-AUTHORITY (OPEN ITEM — not a permit number)"
}
```

