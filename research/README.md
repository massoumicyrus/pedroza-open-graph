# research/ — model research packages (pending full graph ingest)

Verified research packages that every model reads before answering. Family-home street addresses are cited by APN only (PROTOCOL section 5).

## research/murray_nrws/ — Michael Murray & NRWS (canonical)

Michael Murray is the connective tissue between Alfredo Pedroza, Pedroza's donors (including the donor groups named in the Dec 14, 2023 federal subpoena) and the Napa waste-franchise tree (NRWS / Pestoni / Upper Valley Disposal). Read these before answering anything about Murray, NRWS or Napa waste franchises, together with `graph/article/article-murray-*`, `graph/official_custodian/source-murray-*`, `graph/material_path/path-waste-franchise-*`, `graph/entity/napa-recycling-waste-services-consortium-nrws-*` and `graph/contract/*solid-waste*`.

| File | What |
|---|---|
| `REPORT.md` | Murray / NRWS findings report (treasurer, Local People, rate votes, NRWS loan, Assessment Appeals Board) |
| `graph_ingest.jsonl` | Structured Murray / NRWS records (objects + edges) ready for graph ingest |
| `Murray_Complete_Record_2026-11-13.txt` | Complete Murray record (text of the 2026-11-13 PDF) |
| `murray-pedroza-napa-airport.live.md` | Murray–Pedroza–Napa airport article |
| `vichy_doj_findings_2026-12-11.{json,md}` | CPRA 26-1527 Form 460s; 3216 Vichy Ave (APN 049-050-018, Kelley trusts, 10 waste entities); Murray→NRWS deed of trust 2020-0019043 / reconveyance 2026-0014890; Pestoni co-ownership of NRWS + UVDS; DOJ five-county subpoena gap |

## research/atlas_altura/ — Altura split, Atlas Peak parcels, family holdings

| File | What |
|---|---|
| `parcels_groups_4326.geojson` | 67 parcels (EPSG:4326 outlines + attributes) grouped by actor: Pedroza, Pedroza immediate family, Vinedos AP LLC, Peter Read (Circle R / Rocking R / Foss Valley), Walt Ranch / Halls, Altura split |
| `holdings.json` | Per-actor holdings ledger: APN, acquisition/disposition dates and recorded documents, acres, vineyard acres, verified prices, 2026 roll values, GPS |
| `altura_w25_00055_deep_dive_2026-12-11.{md,json}` | W25-00055 / LLA 2110 (Public Works ch. 17.46, 70 days); 4300 Atlas Peak LLC managers incl. Grant Long Jr. (subpoena Item 27); 2025-0008571 sale of APN 049-010-037 to Arora trust; 032-160-011; Atlas Peak Partners LP; Pedroza + Flores deed 2022-0022799 into Napa Valle LLC |
| `enrichment_t846u_2026-12-11.json` | 12 newly enriched LLCs, family roster, plus `t847u_findings` |
| `networth_2005_2026.json` | Year-by-year work and net-worth chronology 2005-2026 |
| `ecp_stats.json` | Napa County erosion-control-plan (vineyard permit) processing-time stats, Track I new vs Track II replant |

## Related

- `inventory/Napa_Supervisors_Substantive_COI_and_Form700_Report_v3.3.{json,md}` — Grok Bot supervisor COI / Form 700 report v3.3 (all five supervisors; JSON is source of truth).
- `handoffs/2026-12-11-grokbot-*.json` — handoff diffs for these packages.
