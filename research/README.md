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
| Murray DOJ findings (`*_doj_findings_2026-12-11.{json,md}`, this directory) | CPRA 26-1527 Form 460s; APN 049-050-018 (3216-block parcel, Kelley trusts, 10 waste entities); Murray→NRWS deed of trust 2020-0019043 / reconveyance 2026-0014890; Pestoni co-ownership of NRWS + UVDS; DOJ five-county subpoena gap |

## research/atlas_altura/ — Altura split, Atlas Peak parcels, family holdings

| File | What |
|---|---|
| `parcels_groups_4326.geojson` | 67 parcels (EPSG:4326 outlines + attributes) grouped by actor: Pedroza, Pedroza immediate family, Vinedos AP LLC, Peter Read (Circle R / Rocking R / Foss Valley), Walt Ranch / Halls, Altura split |
| `holdings.json` | Per-actor holdings ledger: APN, acquisition/disposition dates and recorded documents, acres, vineyard acres, verified prices, 2026 roll values, GPS |
| `altura_w25_00055_deep_dive_2026-12-11.{md,json}` | W25-00055 / LLA 2110 (Public Works ch. 17.46, 70 days); 4300 Atlas Peak LLC managers incl. Grant Long Jr. (subpoena Item 27); 2025-0008571 sale of APN 049-010-037 to Arora trust; 032-160-011; Atlas Peak Partners LP; Pedroza + Flores deed 2022-0022799 into Napa Valle LLC |
| `enrichment_t846u_2026-12-11.json` | 12 newly enriched LLCs, family roster, plus `t847u_findings` |
| `networth_2005_2026.json` | Year-by-year work and net-worth chronology 2005-2026 |
| `ecp_stats.json` | Napa County erosion-control-plan (vineyard permit) processing-time stats, Track I new vs Track II replant |

### Registered agent, entitlement, county-leverage and aquifer packages (2026-12-11)

| File | What |
|---|---|
| `registered_agent_mori_llc_graph_2026-12-11.{json,md}` | Registered-agent lawyer Brandt Ulisses Mori (CA Bar #246353, VGC LLP): 35 itemized entities (15 Napa/Vallejo); 9 companies registered at 1207 Coombs St incl. 3 owned by D4 Planning Commissioner Andrew Mazotti and 5 owned by William H. Phelps (Silver Trail Ventures); White Rabbit Investments LLC / 4300 Atlas Peak LLC / Vinedos AP LLC = 645.63 Atlas Peak acres; 18 parcels / 653.64 ac / $26,241,201 held alongside Vinedos, Pedroza and Llamas; household LLCs missing from Form 700s (AB Group LLC, Llamas Vineyards LLC, La Fe Vineyards LLC); fixed 11-property Pedroza real-estate schedule (1827 Clay St, 1207 Coombs St, 1200 Jefferson St, deeds of trust 2022-0020191, 2025-0008570, 2025-0015109) |
| `networth_2005_2026.json` | Updated: old per-year arrays moved under `legacy_series`; adds `pedroza_asset_schedule`, `pedroza_yearly`, `vinedos_ap_llc_parcels`, `vinedos_total`, `pedroza_entities` |
| `read_vinedos_atlas_collection_entitlements_2026-12-11.{json,md}` | Per-parcel and cumulative planted vs. permitted vineyard acreage for Read (73.10 planted / 236.15 permitted), Vinedos (21.39 / 110.73; 106.09 permitted on the May 2021 lots), Pedroza, 4300 Atlas Peak, White Rabbit (Atlas Reserve Collection), Llamas; permit chronology (P06-01508, P21-00286, 2017-0023581 easement); Atlas Peak comps and ASFMRA planted/permitted value ranges |
| `napa_county_leverage_decision_makers_2026-12-11.{json,md}` | Who controls parcel splits, wells and vineyard permits and how Pedroza placed them: County Surveyor Goshert (R-2017-43/44), PBES Director Bordona (R-2023-108), Public Works Director Lederer, Planning Commissioner Mazotti, Environmental Health supervisor Withrow; LLA 2110 / W25-00055 timing; E25-00038 and E25-00067 same-day issuances |
| `aquifer_water_economics_stranded_entitlements_2026-12-11.{json,md}` | Shared volcanic aquifer (Walt Ranch, Circle S, Circle Oaks CWD; Living Rivers Council v. County of Napa A154253); independent water-duty scenarios vs. 486 AF/yr recharge; no municipal / State Water Project supply on Atlas Peak; well vs. purchased-water cost per AF and per acre; Pedroza's Walt Ranch (21-1269), GSA/GSP, 22-333 and Jul 20, 2022 well-standard votes |

## Related

- `inventory/Napa_Supervisors_Substantive_COI_and_Form700_Report_v3.3.{json,md}` — Grok Bot supervisor COI / Form 700 report v3.3 (all five supervisors; JSON is source of truth).
- `handoffs/2026-12-11-grokbot-*.json` — handoff diffs for these packages.
