# E9 — Dams, Reservoirs, Wells & Water Rights Audit (All 65 Network Parcels)
**Date:** December 18, 2026 · **Wave:** Wave-3 (Task E9) · **Scope:** 65 Active Network Parcels + Reference Parcel `032-550-004` (Foss Valley Dam)

**Primary Databases Queried Live (2026-12-18):**
- Napa County ArcGIS `Parcels_Public` (65/66 parcels fetched; `004-291-015` retired/absent), `Water_Bodies` (all 2,256 polygons), `Ground_Water_Deficient_Area` (MST Units 1–3), `B118_GroundwaterBasins_NapaCounty`
- USACE **National Inventory of Dams (NID)** & California **DSOD** (`https://nid.sec.usace.army.mil/api`, updated 2026-12-17)
- SWRCB **eWRIMS Points of Diversion** (`https://gispublic.waterboards.ca.gov/arcgis/rest/services/Water_Rights/Points_of_Diversion/MapServer/0`, all 2,473 Napa County PODs)
- California DWR **Well Completion Reports (WCRs)** via CNRA CKAN DataStore (`8da7b93b-4e69-495d-9caa-335691a1896b`, all Napa County WCRs matched by exact APN, retired APN, street address, and polygon containment, excluding PLSS TRS centroids from primary violation claims)
- **SVWQC Region 5 ILRP** (`SVWQC_NonMemberParcels_2024_APPLET`, `July2025_MemberParcels`, `SVWQC_parcel_memberparcels_APPLET_v2`) & Napa County **PBES Accela** (`pbes_live.json`)

---

## Executive Verdict — Strictly Net-New Grade-A Hits

1. **937-Foot, 300 GPM Irrigation Well Drilled Inside the MST Groundwater-Deficient Area While Pedroza Was in Office (`049-242-001`, 3162 Vichy Ave — Esteban Llamas) [Grade A]:**
   Live DWR records prove that under Napa County permit **`E24-00062`** (issued **April 10, 2024**, eight months before Alfredo Pedroza left the Board of Supervisors), a **937-foot-deep, 300.0 GPM** well classified as **`Water Supply Irrigation - Landscape`** was completed on **June 21, 2024** (**`WCR2024-005764`**), replacing a destroyed 250-foot domestic well (**`WCR2024-009870`**, October 9, 2024). The parcel sits in **MST Groundwater-Deficient Area Unit 3** (`NCC Ch. 13.15` — zero-net-increase extraction cap), has **3.373 acres of vines still outside ECP `P21-00241`**, and carries prior MST Groundwater Permit **`E21-00645`** (issued September 20, 2022 to prior owner Dugan KFFP LLC alongside unpermitted-vineyard NOV **`CE22-00199`**). A 300 GPM (1.33 AF/day) irrigation well in MST Unit 3 demands immediate CPRA audit of `E24-00062` and `E21-00645` meter logs and extraction caps.

2. **Double Domestic Misclassification on `034-190-018` (2200 W Oak Knoll Ave — Lamoreaux DOT Candidate, 12.183-Acre Vineyard + 0.733-Acre Ag Pond) [Grade A]:**
   The parcel's only active surface water right for its 0.733-acre Ag Pond (`Water_Bodies oid=165205`) is **eWRIMS `D030481`** (`POD 38873`, Phillip Lamoreaux, `7.8 AF` face / `7.0 AF` storage on Dry Creek) — a **Small Domestic Use Registration**, which **Water Code § 1228.1 strictly prohibits from commercial agricultural irrigation** — while adjacent Appropriative Application `A031361` (15 AF) was **Cancelled**. On top of that, on **September 1, 2023**, a **799-foot, 200.0 GPM** commercial-scale well (**`WCR2023-009884`**, Permit **`E23-00074`**) was permitted as **`Water Supply Domestic`**.

3. **Circle S Dam vs. Foss Valley Dam — Full Primary-Record Resolution (Both HIGH-HAZARD DSOD Dams on Milliken Creek) [Grade A]:**
   - **Circle S Dam (`NID CA01141` / `DSOD 2417.0`, 131 AF, 9 ac, 28 ft high, HIGH Hazard Potential, inspected `2025-02-12`):** Owned of record by **`Circle R Ranch LLC`** (Peter Read) and sits **directly on `032-550-013`** (`Water_Bodies oid=165094`, 8.051 ac Ag Pond straddling `032-550-013` [7.958 ac] and `032-550-020` [0.093 ac]). Its two licensed eWRIMS rights (`A022999` 48 AF + `A024836` 83 AF = **131.0 AF**) match DSOD capacity, **but 21.926 acres of vines on `032-550-013` sit outside ECP `P06-01508`** around a High-Hazard DSOD reservoir draining into City of Napa's Milliken Reservoir.
   - **Foss Valley Dam (`NID CA01268` / `DSOD 2415.0`, 800 AF, 31 ac, 56 ft high, HIGH Hazard Potential, inspected `2025-02-12`, owner of record `Atlas Peak Vineyards`):** **CLEARED OF NETWORK OWNERSHIP.** Sits on **`032-550-004`** (`3700 Soda Canyon Rd`, remapped from `032-080-039`), owned by **Antinori California Inc.** (formerly Atlas Peak Vineyards / Antica Napa Valley), confirmed by five eWRIMS rights held by `ANTINORI CALIFORNIA` (`A027295` 547 AF, `A027296` 49 AF, `A028794` 301 AF, `A029328` 210 AF [`FOSS VALLEY RESERVOIR`], `A020372` 7 AF). However, Antinori's Milliken Creek PODs (`A027295 POD 44487` and `A029328 POD 38311`) sit **79.0 feet** from Read's `032-550-013` boundary, making Antinori a major adjacent senior water-right holder on Milliken Creek.

4. **Pattern of High-Yield "Domestic" Wells & Unpermitted/Livestock-Only Ponds Across Read, Mori & Pedroza Vineyards [Grade A]:**
   - **`032-550-024` (3675 Atlas Peak Rd — Read, 29.009 ac vineyard, Milliken DWD):** New **398-ft, 200.0 GPM** well permitted as **`Water Supply Domestic`** on August 10, 2022 (**`WCR2022-009720`**, `E22-00379`).
   - **`032-550-022` (3683 Atlas Peak Rd — Read, 7.203 ac vines 100% outside ECP + 0.452-ac Pond `oid=165102`):** Only active eWRIMS right is **`L032118` (2.0 AF Livestock Stockpond Registration)** while `S022157` (`Foss Meadow LLC`) is **Inactive** — zero commercial irrigation surface water right — plus two high-yield "Domestic" wells (**`WCR2020-016866`**, `E20-00509`, 70 GPM; **`WCR2017-012189`**, 120 GPM) and a 300 GPM "Monitoring" well (`WCR2017-012192`).
   - **`032-120-032` (4300 Atlas Peak Rd — Mori, 12.114 ac vineyard, Region 5 Non-Member + 0.316-ac Pond `oid=166586`):** **ZERO eWRIMS water right** for its pond; only completed well is a **3.0 GPM Domestic well** (`WCR2020-008775`, `E18-00177`), and a March 2025 300-ft drilling attempt (`WCR2025-003508`, `E25-00038`) ended in **Drill and Destroy**.
   - **`032-160-089` (4110 Atlas Peak Rd — Pedroza / Vinedos AP, 5.604 ac vineyard, Region 5 Non-Member):** **ZERO eWRIMS water right**; only completed well is a **3.5 GPM Domestic well** (`WCR2022-002155`, `E21-00412`, August 12, 2021 — 3 months after the $2M Read deal) plus a 280-ft Drill and Destroy (`WCR2022-002157`).

5. **13 Network Parcels Inside MST Groundwater-Deficient Area — Missing Permits & Unaudited Legacy Permit `90-00093` [Grade A]:**
   - **`049-250-009` (3149 Vichy Ave — Pedroza, MST Unit 3):** Only a 1978 Domestic well (`WCR0098379`, 50 GPM); **zero `NCC Ch. 13.15` Groundwater Permit** across 34 PBES records.
   - **`061-140-016` (2112 Monticello Rd — Mori, 3.888 ac unpermitted vineyard, MST Unit 3):** Zero modern WCRs, zero eWRIMS rights, **zero `NCC Ch. 13.15` Groundwater Permit** across 31 PBES records (legacy 1964/1980/1991 wells only).
   - **`049-010-037` (2119 Monticello Rd — Pedroza, MST Unit 3):** PBES Accela reveals an active legacy MST Groundwater Permit (**`90-00093`**, issued 2004-10-18, inspected 2013-08-06, last correspondence 2020-08-11 to prior owner) — zero post-2020 compliance filings visible in Accela.
   - **`046-351-011` (2110 Penny Ln — Flores, 2.74 ac vineyard, MST Unit 1):** Only recent WCR is the October 18, 2024 **destruction** of a 20-ft domestic well (`WCR2024-011661`, `E24-00222`); zero active irrigation well and **zero `NCC Ch. 13.15` Groundwater Permit**.

6. **Entity-Link Proof on `047-280-022` (1190 Bayview Ave — Flores) & Waste-Network Groundwater Monitoring (`027-450-027` & `020-120-020`) [Grade A]:**
   - **`047-280-022`:** Licensed eWRIMS right **`A029742`** (`POD 15329`, 4.4 AF storage for 0.726-ac Ag Pond `oid=165490`) is held in the name of **`PEARLS FARM LABOR INC`** (Flores Martinez's FLC), directly proving operational linkage on the Thriving Vineyards LLC parcel.
   - **`027-450-027` (1285 Whitehall Ln — Pestoni / UVDS / former Clover Flat HQ):** Five shallow **groundwater monitoring wells** drilled in Aug 2022 (`E22-00551`) and Oct 2024 (`E24-00400`, `WCR2025-003107/3137/3144`, 20–60.5 ft deep) alongside its 1.759-ac Ag Pond (`oid=165008`, Chavez-Leeds water rights).
   - **`020-120-019..024` (Clover Flat Landfill):** Active landfill groundwater monitoring well work on `020-120-020` (`E20-00593`, Dec 2020: `WCR2021-000834/836/837`) sitting **1,059–1,207 ft** from two neighboring **HIGH-HAZARD** DSOD dams (`Araujo Reservoir No. 1` CA01607 & `No. 2` CA01608).

7. **Net-New 4th Region 5 SVWQC Unenrolled Non-Member Parcel (`032-160-084`, La Fe) & Exact P06-01508 Condition 6 Semi-Annual Reporting Calendar [Grade A]:**
   - Live SVWQC query confirms **`032-160-084` (La Fe, Vinedos AP LLC, 16.414 ac vines)** is explicitly listed in **`SVWQC_NonMemberParcels_2024_APPLET` (`OBJECTID 1339649`, County: Napa)** — expanding confirmed Region 5 ILRP non-members to **4 parcels / 48.97 acres of active vineyards** (`032-160-084`, `032-120-027`, `032-120-032`, `032-160-089`) with **0 hits** in `July2025_MemberParcels` and `SVWQC_parcel_memberparcels_APPLET_v2`.
   - **P06-01508 Condition 6:** **10 consecutive semi-annual reporting cycles** have elapsed since July 2021 (`H2 2021` through `H1 2026`, with `H2 2026` due January 2027) with zero hydrogeologist reviews or Condition 6 enforcement hearings, even as La Fe (`032-160-084`) pumped from off-parcel 400-GPM Ag well **`WCR2006-005838`** (660 ft, APN `32-80-66` -> unplanted lot `032-160-085`) and Read drilled new 70-GPM and 200-GPM wells.

---

## Section 1 — Complete Dam & Surface Water Body Matrix (All Intersections Across 65 Parcels + `032-550-004`)

| APN | Owner / Unit | Water_Bodies OID & Size | NID / DSOD Dam | eWRIMS Water Rights | Compliance Verdict |
|---|---|---|---|---|---|
| `032-550-013` / `032-550-020` | Read / Circle R Ranch LLC | `oid=165094` (8.051 ac Ag Pond: 7.958 ac / 0.093 ac) | **Circle S** (`CA01141` / `DSOD 2417.0`, 131 AF, 28 ft, **HIGH Hazard**, insp `2025-02-12`) | `A022999` (48 AF Lic) + `A024836` (83 AF Lic) = 131 AF | **Grade A:** Rights match capacity, but 21.926 ac unpermitted vines surround a High-Hazard dam above Milliken Reservoir. |
| `032-550-004` *(Ref)* | **Antinori California Inc.** *(formerly Atlas Peak Vineyards)* | `oid=165082` (30.485 ac), `165080` (9.565 ac), `165087` (3.422 ac) | **Foss Valley** (`CA01268` / `DSOD 2415.0`, 800 AF, 56 ft, **HIGH Hazard**, insp `2025-02-12`) | `A027295` (547 AF), `A027296` (49 AF), `A028794` (301 AF), `A029328` (210 AF), `A020372` (7 AF) — all Antinori | **Grade A (CLEARED):** Not Read/Pedroza owned. Antinori PODs sit 79 ft from Read's `032-550-013` (senior Milliken Cr standing). |
| `034-190-018` | Lamoreaux DOT (2200 W Oak Knoll) | `oid=165205` (0.733 ac Ag Pond) | None | **`D030481` (Registration Domestic, 7.8 AF)**; `A031361` (15 AF **Cancelled**); `S016780` (Statement) | **Grade A:** Domestic Registration bars commercial vineyard irrigation (Water Code § 1228.1); 200 GPM Domestic well (`E23-00074`). |
| `032-550-022` | Read / Circle R / Foss Valley Ranch LLC | `oid=165102` (0.452 ac Pond) | 494 ft from Circle S | **`L032118` (Registration Livestock, 2.0 AF)**; `S022157` (**Inactive**) | **Grade A:** Livestock-only registration; zero active commercial irrigation surface water right. |
| `032-120-032` | Mori / 4300 Atlas Peak LLC | `oid=166586` (0.316 ac Pond) | None | **NONE** | **Grade A:** Unpermitted/unregistered pond + only a 3.0 GPM Domestic well + 2025 dry hole (`E25-00038`) for 12.114 ac vines. |
| `049-242-001` | Llamas (3162 Vichy Ave, MST Unit 3) | `oid=165256` (0.616 ac Ag Pond, drained 2021) | None | **NONE** | **Grade A:** Pond drained 2021; replaced with June 2024 **937-ft, 300 GPM Irrigation well (`WCR2024-005764`, `E24-00062`)** in MST Unit 3. |
| `047-280-022` | Flores / Thriving Vineyards (1190 Bayview) | `oid=165490` (0.726 ac Ag Pond) | None | `A029742` (4.4 AF Lic — **`PEARLS FARM LABOR INC`**) | **Grade A:** Direct FLC-to-parcel proof; zero DWR WCRs on file. |
| `027-450-027` | Pestoni / UVDS (1285 Whitehall Ln) | `oid=165008` (1.759 ac Ag Pond) | None | `A023930` (5 AF), `A026453A` (6.6 AF), `A026453B` (11.6 AF) (Chavez-Leeds) | **Grade A:** Pond permitted; 5 recent shallow groundwater monitoring wells (2022–2024, `E22-00551` & `E24-00400`). |
| `057-110-073` | NRWS / NCRWS | `oid=166671` (0.175 ac Waste Water Pond) | None | **NONE** | **Grade A:** Industrial wastewater pond — verify Region 2 WDR/stormwater compliance via CPRA. |

*(Note: Per Guardrail #5, APN `032-550-014` is explicitly excluded as a violation parcel — `CE26-00291` was a PBES clerical typo for `032-160-084`.)*

---

## Section 2 — All 13 Network Parcels Inside Napa's MST Groundwater-Deficient Area (`NCC Ch. 13.15`)

| APN | Address | Unit / Entity | MST Unit | DWR WCRs (Non-TRS / Exact APN) | PBES GW Permit Status |
|---|---|---|---|---|---|
| `049-242-001` | 3162 Vichy Ave | Esteban Llamas (5.989 ac vines) | **Unit 3** | **`WCR2024-005764`** (`E24-00062`, **2024-06-21**, **937 ft, 300 GPM Irrigation**); `WCR2024-009870` (250 ft Domestic destroyed) | **`E21-00645`** (2022-09-20 to Dugan KFFP LLC); `CE22-00199` NOV; audit `E24-00062` MST cap compliance |
| `049-250-009` | 3149 Vichy Ave | Alfredo Pedroza (post-2014 vines) | **Unit 3** | `WCR0098379` (1978, 470 ft, 50 GPM **Domestic**) | **NONE** (0 GW permits in 34 PBES records) |
| `061-140-016` | 2112 Monticello Rd | Brandt Mori / Silver Trail (3.888 ac unpermitted vines) | **Unit 3** | **NONE** (0 modern WCRs) | **NONE** (legacy 1964/1980/1991 wells; 0 GW permits in 31 PBES records; `CE23-00181` NOV) |
| `049-010-037` | 2119 Monticello Rd | Alfredo Pedroza (2024 Form 700) | **Unit 3** | **NONE** | **Active legacy Permit `90-00093`** (issued 2004-10-18, last corr. 2020-08-11) — audit post-2020 compliance |
| `049-050-018` | 3216 Vichy Ave | Greg Kelley / NRWS HQ (7 waste entities) | **Unit 3** | **NONE** | CPRA required |
| `046-351-011` | 2110 Penny Ln | Flores / Thriving Vineyards (2.74 ac vines) | **Unit 1** | `WCR2024-011661` (`E24-00222`, 2024-10-18, **Destruction** of 20-ft Domestic well) | **NONE** (1967 well only; 0 GW permits in 38 PBES records; `CE21-00007` NOV) |
| `039-320-004` | 1784 Monticello Rd | Bazan Vineyard Management LLC | **Unit 3** | `WCR2006-002331` (2006, 310 ft, 100 GPM **Domestic**); `WCR2009-000240` (Destruction) | CPRA required |
| `006-296-017` | 1660 King Ave | Lamoreaux residential candidate | **Unit 2** | None | Residential / municipal water check |
| `045-020-029` | 32 Kimberly Ct | Michael Murray / NVIG LLC | **Unit 2** | None | Residential |
| `046-113-013` | 247 Saffron Ct | Heritage Vineyard Management | **Unit 1** | None | Residential |
| `060-080-016` | 130 Bonniebrook Dr | Michael Murray / NVIG LLC | **Unit 3** | None | Residential |
| `060-320-005` | 1600 Atlas Peak Rd #480 | Michael Murray (Napa Valley Worm Farm) | **Unit 3** | None | Residential/condo |
| `061-161-011` | 150 Silverado Springs Dr | AP Advisors Group LLC | **Unit 3** | None | Residential |

---

## Section 3 — P06-01508-ECPA Condition 6 Semi-Annual Hydrogeologist Reporting Schedule (July 2021 – December 2026)

Under **P06-01508-ECPA Condition 6**, groundwater monitoring data must be reviewed by a County-approved hydrogeologist **prior to each new development phase**, with semi-annual groundwater monitoring reports submitted to Napa County PBES. Across the **16 active P06-01508 parcels** (6 Vinedos AP LLC + 10 Peter Read / Circle R parcels; excluding cleared `032-550-014`):

- **Missing Pre-Phase Hydrogeologist Review:** Vinedos AP cleared and planted **16.414 acres** on La Fe (`032-160-084`, June–September 2022) using off-parcel 400-GPM Ag well **`WCR2006-005838`** (660 ft, on unplanted lot `032-160-085`) with **zero pre-phase hydrogeologist approval** on file.
- **10 Elapsed Semi-Annual Reporting Cycles (July 2021 – June 2026) + Cycle 11 Pending (Jan 2027):**
  1. `H2 2021` (Jul–Dec 2021 — due Jan 2022): **MISSING**
  2. `H1 2022` (Jan–Jun 2022 — due Jul 2022): **MISSING**
  3. `H2 2022` (Jul–Dec 2022 — due Jan 2023): **MISSING** *(La Fe cleared/planted; Read drilled 200 GPM well `WCR2022-009720` on `032-550-024`)*
  4. `H1 2023` (Jan–Jun 2023 — due Jul 2023): **MISSING**
  5. `H2 2023` (Jul–Dec 2023 — due Jan 2024): **MISSING**
  6. `H1 2024` (Jan–Jun 2024 — due Jul 2024): **MISSING**
  7. `H2 2024` (Jul–Dec 2024 — due Jan 2025): **MISSING**
  8. `H1 2025` (Jan–Jun 2025 — due Jul 2025): **MISSING**
  9. `H2 2025` (Jul–Dec 2025 — due Jan 2026): **MISSING**
  10. `H1 2026` (Jan–Jun 2026 — due Jul 2026): **MISSING**
  11. `H2 2026` (Jul–Dec 2026 — due Jan 2027): *Upcoming*
- **Enforcement Lever:** Non-compliance with Condition 6 triggers a **P06-01508 revocation hearing** and an immediate **permit hold under `NCC § 15.08.040`** freezing **87.97 unplanted entitled vineyard acres** across Vinedos AP's Atlas Peak parcels.

---

## Section 4 — RWQCB Region 2 & Region 5 ILRP Update (All 65 Network Parcels)

- **CVRWQCB Region 5 (`Order No. R5-2014-0030-R1` — Central Valley ILRP / SVWQC):**
  - **4 Confirmed Unenrolled Non-Member Vineyard Parcels (48.97 acres total)** — all explicitly listed in `SVWQC_NonMemberParcels_2024_APPLET` (`County='Napa'`) and returning **0 hits** in `July2025_MemberParcels` and `SVWQC_parcel_memberparcels_APPLET_v2`:
    1. **`032-160-084`** (La Fe — Vinedos AP LLC, 16.414 ac vines, 0.7% Putah Creek): `OBJECTID 1339649` *(NET-NEW in E9)*
    2. **`032-120-027`** (4310 Atlas Peak Rd — Mori, 14.842 ac vines): `OBJECTID 1339552`
    3. **`032-120-032`** (4300 Atlas Peak Rd — Mori, 12.114 ac vines): `OBJECTID 1339548` *(retired APN `032120015000`)*
    4. **`032-160-089`** (4110 Atlas Peak Rd — Vinedos AP LLC, 5.604 ac vines): `OBJECTID 1339644` *(prior APN `032160079000`)*
- **SF Bay RWQCB Region 2 (`Order No. R2-2017-0033` — Napa River Vineyard General Permit):**
  - **8 Network Vineyard Parcels** exceed the `>= 5.0 ac` single-parcel enrollment threshold: `032-160-084` (16.414 ac), `032-550-013` (25.937 ac), `032-550-022` (7.203 ac), `032-550-023` (10.974 ac), `032-550-024` (29.009 ac), `047-280-022` (7.675 ac), **`034-190-018`** (12.183 ac, Dry Creek), and **`049-242-001`** (5.989 ac, Sarco Creek). Targeted CPRA to SF Bay RWQCB Region 2 (Vineyard Program) is required to confirm GeoTracker NOI/Farm Plan/Annual Report filings.

---

## Section 5 — Priority Targeted CPRAs (Read-Only Next Steps)
1. **Napa County PBES (Environmental Health / Water Resources):** Complete permit files, hydrogeologic reviews, extraction caps, and annual meter logs for **`E24-00062` & `E21-00645`** (`049-242-001`, 3162 Vichy Ave — 937-ft 300 GPM MST well), **`90-00093`** (`049-010-037`, 2119 Monticello Rd — Pedroza MST GW permit), **`E22-00379`** (`032-550-024`, 200 GPM Domestic well), **`E20-00509`** (`032-550-022`, 70 GPM Domestic well), **`E23-00074`** (`034-190-018`, 200 GPM Domestic well), and **`E24-00400`** (`027-450-027`, 1285 Whitehall Ln monitoring wells).
2. **SWRCB Division of Water Rights (Enforcement):** Inspection/use-verification records for **`D030481`** (`034-190-018`, Domestic Registration on 12.183-ac vineyard) and **`L032118`** (`032-550-022`, Livestock Registration on 7.203-ac vineyard), plus notice of unregistered pond `oid=166586` (`032-120-032`).
3. **SF Bay RWQCB Region 2 & CVRWQCB Region 5:** Enrollment/NOI status under `R2-2017-0033` (all 8 `>=5 ac` parcels) and `R5-2014-0030-R1` (all 4 SVWQC non-member parcels), plus GeoTracker monitoring files for `027-450-027` (`1285 Whitehall Ln`) and `057-110-073` (NRWS wastewater pond).
