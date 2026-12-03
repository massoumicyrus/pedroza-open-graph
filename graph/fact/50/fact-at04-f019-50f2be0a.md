# part_vii_director_expansion_join

`fact:AT04-F019` · type `fact` · [JSON](fact-at04-f019-50f2be0a.json)

## Record

- **id**: fact:AT04-F019
- **type**: fact
- **name**: part_vii_director_expansion_join
- **text**: graph:donor-and-contractor-sets
- **quote**: graph:donor-and-contractor-sets
- **src**: 

```
Expansion completed: 63 PersonNm surface entries extracted from the 8 OLE Health IRS e-file XML returns in ole-health/xml/ (all EIN 23-7221695). Name-variant normalization (an AT-01 pass inside this task): Andrew P Torge=Andrew Torge; Patricia/Patti/Patricia Patti McFarland; Beatrice/Betty Labastida; Madeline/Mady Hernandez; Jennifer/Jennifer Ann Wilson; Deborah/Deb Goodin; Allison Crisp with/without DO MPH; Teresa Shinder with/without DO FAAP. Exact-name joins against the graph's person/donor set produced 5 hits: Alicia Hardy (CEO), Sonia Tolbert (Chief Development Officer — the office Brenda Pedroza's philanthropy role sits under; Pedroza podcast Ep. 36 guest, 2025), Pete Richmond (Vice Chair, OLE Operating Board; Secretary, OLE Foundation Board), Ridge Tolbert (patient board member via the CommuniCare side of the 2023 merger; surname match with Sonia resolved toward coincidence in the corpus, relationship UNSOURCED), Melissa Marshall (CommuniCare CEO pre-merger, FYE2023 comp $341,657; OLE Chief Strategy Officer at merger; departed Mar 2024 with $219,531 severance — the only severance in any OLE year read). The remaining Part VII names have NO exact match in the graph's donor or contractor sets; one surname-only overlap (Richard Jones vs donor James Jones) is not a match and was not merged. | ole-health/xml/*.xml (8 IRS e-file returns, EIN 237221695); graph/objects.jsonl and graph/edges.jsonl join run 2026-11-10; vm-round/vm07-intermediaries/edges.tsv (Richmond, Tolbert edges)
```

- **evidence_status**: PRIMARY
- **observed_at**: 
- **predicate**: part_vii_director_expansion_join
- **provenance**: 

```json
[
 {
  "locator": "facts.jsonl:29987",
  "source_id": "document:napa-working-graph:2026-11-18:bf4d4b449b7a2f09",
  "source_sha256": "62a33402fec112c03f67ee1f371b280b7a8ffd9912bd9218517bd2229be00ce0"
 }
]
```

- **subject**: organization:ole-health
- **visibility**: public

- **value**: 

```json
{
 "date": "",
 "grade": "PRIMARY",
 "id": "AT04-F019",
 "object": "graph:donor-and-contractor-sets",
 "predicate": "part_vii_director_expansion_join",
 "source": "Expansion completed: 63 PersonNm surface entries extracted from the 8 OLE Health IRS e-file XML returns in ole-health/xml/ (all EIN 23-7221695). Name-variant normalization (an AT-01 pass inside this task): Andrew P Torge=Andrew Torge; Patricia/Patti/Patricia Patti McFarland; Beatrice/Betty Labastida; Madeline/Mady Hernandez; Jennifer/Jennifer Ann Wilson; Deborah/Deb Goodin; Allison Crisp with/without DO MPH; Teresa Shinder with/without DO FAAP. Exact-name joins against the graph's person/donor set produced 5 hits: Alicia Hardy (CEO), Sonia Tolbert (Chief Development Officer — the office Brenda Pedroza's philanthropy role sits under; Pedroza podcast Ep. 36 guest, 2025), Pete Richmond (Vice Chair, OLE Operating Board; Secretary, OLE Foundation Board), Ridge Tolbert (patient board member via the CommuniCare side of the 2023 merger; surname match with Sonia resolved toward coincidence in the corpus, relationship UNSOURCED), Melissa Marshall (CommuniCare CEO pre-merger, FYE2023 comp $341,657; OLE Chief Strategy Officer at merger; departed Mar 2024 with $219,531 severance — the only severance in any OLE year read). The remaining Part VII names have NO exact match in the graph's donor or contractor sets; one surname-only overlap (Richard Jones vs donor James Jones) is not a match and was not merged. | ole-health/xml/*.xml (8 IRS e-file returns, EIN 237221695); graph/objects.jsonl and graph/edges.jsonl join run 2026-11-10; vm-round/vm07-intermediaries/edges.tsv (Richmond, Tolbert edges)",
 "subject": "organization:ole-health"
}
```


## Links out (this → other)

**about** (1)

- [OLE Health](../../organization/88/organization-ole-health-88db2b4e.md) `organization:ole-health`

