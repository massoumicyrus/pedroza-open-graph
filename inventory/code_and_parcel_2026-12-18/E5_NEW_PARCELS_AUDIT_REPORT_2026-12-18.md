# E5 Audit Report: Live GIS, Slope, Stream-Setback, ECP, Water Board, PUR & Form 700 Audit of 24 Parcels (21 New E2 APNs + 3 Muse Cross-Verification APNs)

**Date:** December 18, 2026  
**Scope:** Live Napa County ArcGIS REST audit (`Parcels_Public`, `Agriculture_Public`, `Erosion_Control_Plans_public`, `Streams_NapaCounty_Public`, `Significant_Streams`, `Zoning`, `Williamson_Act_Parcels_Public`, `Domestic_Water_Drainage`, `Major_Basins`, `Drainages`, `Ground_Water_Deficient_Area`), USGS 3DEP Elevation slope sampling, Napa County Historic OrthoImagery (1993–2025), SVWQC Region 5 ILRP layers, SF Bay RWQCB Region 2 Order `R2-2017-0033` thresholds, local AgComm PUR/CalAgPermits datasets, and primary Michael Murray Form 700 PDFs (`Ex31`–`Ex45`).  
**Guardrails Applied:** `Vinedos Distribution, LLC` (`#670515`) excluded; zero `§ 1695.7` grower liability asserted on `3162 Vichy Ave` (`049-242-001`); every finding graded A/B/C with primary-source proof; zero external filings or messages sent.

---

## Executive Summary — Net-New Grade-A Findings (4 Parcels)

Across all **24 audited parcels** (21 brand-new E2 entity parcels + Esteban Llamas `049-242-001` + Michael Murray `060-080-016` & `045-020-029`), live GIS, historic aerials, PUR records, and primary Form 700 PDFs verified **4 Grade-A violations**, **6 Grade-B enforcement/regulatory flags**, and **14 Grade-C clean/no-GIS-violation parcels**:

1. **APN `061-140-016-000` (`2112 Monticello Rd`, 5.51 ac — Brandt Mori / `Silver Trail Ventures LLC`, registered inside Pedroza's `1207 Coombs St #3`, directly across from Pedroza's unpermitted `2119 Monticello Rd`) — GRADE A (DUAL VIOLATION + T&M PUR LINK):**
   - **Unpermitted ECPA Planting & Replant (`NCC § 18.108.070`):** Live `Agriculture_Public` maps **`3.888 ac`** of vineyard with **ZERO Erosion Control Plan (`0.0 ac` in `Erosion_Control_Plans_public`)**. USGS 3DEP slope sampling shows **`4/5` points >= 5%** (`min 4.8%`, `mean 6.1%`, `max 9.0%`), squarely above Napa County's 5% ECPA trigger.
   - **Non-Grandfathered Planting & 2021 Clearing Confirmed by Historic Aerials:** Napa County OrthoImagery proves the parcel was **100% bare pasture in 1993 and 2002**, newly planted to vineyard by **2005**, and **ripped/graded to bare soil again in 2021** — all with zero ECP on file.
   - **Non-Grandfathered Stream Setback Encroachment (`NCC § 18.108.025`):** Vineyard sits **`19.5 ft`** from a mapped Napa County stream (`Milliken Creek - Main Fork` drainage, Groundwater Deficient Area) where `NCC § 18.108.025` requires a **`45 ft`** setback at `4.9%` bank slope — a **`25.5 ft` encroachment** that cannot claim pre-1991 grandfathering because the vineyard was planted after 2002.
   - **Active T&M Agricultural Services PUR Operation:** Local AgComm PUR data (`target_purs.json`) shows **`67` live PUR records** at **`2112 MONTICELLO RD`** (`Site ID 5D-2`, `FREETHY VINEYARD`, 2025-02-21 to 2026-07-01) filed by **`T & M AGRICULTURAL SERVICES LLC`** under **Permit `2800501`** — the exact same operator farming `493 Dowdell Ln` (`009-120-065`).

2. **APN `049-242-001-000` (`3162 Vichy Ave`, 9.56 ac — Esteban Llamas, Muse Cross-Verification) — GRADE A (EXCEEDS MUSE FIGURE):**
   - **Unpermitted Vineyard Outside ECP (`NCC § 18.108.070`):** Live Napa GIS confirms **`5.989 ac`** total mapped vineyard, **`2.616 ac`** covered by **ECP `P21-00241`** (`Ag Track II Replant`, applied `2021-09-15`, approved `2021-10-13`, `2.6 ac` across Block B `0.3 ac` & Block C `2.3 ac`), and **`3.373 ac` of vineyard sitting OUTSIDE every ECP polygon** — exceeding Muse's `2.683 ac` figure by `0.690 ac`.
   - **Slope & Post-1993 Expansion:** USGS 3DEP sampling specifically on the outside-ECP vineyard polygon shows **`2/8` points >= 5%** (`7.5%`, `9.4%`; parcel-wide vineyard slope reaches **`22.7%`**, `5/9` points >= 5%). Napa County OrthoImagery (1993–2025) confirms the central/southern/eastern flats were bare pasture and a pond in 1993, expanded into vineyard between 1993 and 2005–2018, and had the pond drained/graded by 2021–2025.
   - **Water Board & Setback Verification:** Total vineyard (`5.989 ac`) exceeds the **`5.0 ac` threshold** for SF Bay RWQCB Region 2 General Order **`R2-2017-0033`** (Region 2 CPRA required to confirm enrollment). Parcel is **NOT** in Milliken Domestic Water Drainage (`17,953 ft` from Milliken Reservoir) and has **NO stream setback violation** (`102.3 ft` vs `85 ft` required at `32.4%` slope). Per guardrail, **no `§ 1695.7` grower liability** is asserted on `3162 Vichy Ave`.

3. **APN `045-020-029-000` (`32 Kimberly Ct`, 0.33 ac — Michael Murray / `Napa Valley Investment Group LLC`, Muse Cross-Verification) — GRADE A (SWORN SAME-DAY FORM 700 CONTRADICTION):**
   - Live Napa GIS confirms `045-020-029-000` is **`32 Kimberly Ct`**, `0.33 ac`, `LU 11` (SFR), City of Napa (`GW Deficient Area = True`).
   - Primary Form 700 PDFs on disk prove that on **March 24, 2019**, Michael Murray signed and filed **two sworn 2018 Annual Form 700s 66 minutes apart** for the **exact same property (`32 Kimberly Court`)**, swearing under penalty of perjury to **two completely different tenants paying >= $10,000 in rent**:
     - **City of Napa Planning Commission (`Ex43_Murray_City700_2018_filed_2019-03-24_v2.pdf`, filed `03/24/2019 06:15 PM`, Schedule B Attachment p. 5 of 6):** `ASSESSOR PARCEL NUMBER OR STREET ADDRESS : 32 Kimberly Court` -> `LIST OF SOURCES OF RENTAL INCOME OF $10,000 OR MORE`: **`Kelley Aimar`**.
     - **Napa County Assessment Appeals Board (`Ex31_Murray_Form700_2018_filed_2019-03-24_v2.pdf`, filed `03/24/2019 07:21 PM`, Schedule B Attachment p. 5 of 6):** `ASSESSOR PARCEL NUMBER OR STREET ADDRESS : 32 Kimberly Court` -> `LIST OF SOURCES OF RENTAL INCOME OF $10,000 OR MORE`: **`Jason Perez`**.
   - Direct violation of **Gov. Code §§ 81004, 87206** and **Penal Code § 118** (contradictory sworn statements under penalty of perjury filed 66 minutes apart). `32 Kimberly Ct` is disclosed on Murray's 2014–2020 Form 700s and disappears in 2021 (`Ex34`).

4. **APN `034-190-018-000` (`2200 W Oak Knoll Ave`, 39.74 ac — Lamoreaux DOT Candidate) — GRADE A (POST-2005 EXPANSION + STREAM SETBACK + REGION 2 >=5 AC):**
   - Live Napa GIS maps **`12.183 ac`** of vineyard (`82.6% AP` / `17.4% AW`) with **ZERO ECP (`0.0 ac`)**.
   - USGS 3DEP slope reaches **`13.6%`** (`1/5` points >= 5%), and the vineyard sits **`34.7 ft`** from **Dry Creek** (a mapped `Significant Stream`) where `NCC § 18.108.025` requires **`55 ft`** at `14.3%` slope (**`20.3 ft` encroachment**).
   - Historic aerials (1993–2018) show that while the east-bank vineyard pre-dated 1993, a **brand-new west-bank vineyard block was planted between 2005 and 2011** (bare green pasture in 2005 -> full vineyard rows in 2011–2018) with zero ECP on file. Total vineyard (`12.183 ac`) also exceeds the `5.0 ac` threshold for SF Bay RWQCB Region 2 Order `R2-2017-0033`.

---

## Grade-B Regulatory, Zoning & Water Board Flags (6 Parcels)

| APN | Address | Subject / Entity | Acres | Vines (ac) | Grade-B Finding |
|---|---|---|---|---|---|
| `060-080-016-000` | `130 Bonniebrook Dr` | Michael Murray / `Napa Valley Investment Group LLC` | 0.05 | 0.0 | Verified Murray NVIG condo/townhome (`LU 12`, `PD` zoning, `62.8 ft` from Milliken Creek Significant Stream); disclosed on 2020–2023 Form 700s (`Ex33`–`Ex36`), replacing `32 Kimberly Ct` in 2021. Verify deed acquisition date & >=$10k tenant reporting. |
| `009-120-065-000` | `493 Dowdell Ln` | T&M Ag Services (`Tiara Fria`) | 124.62 | 114.681 | **Williamson Act = True**, **346 PURs** (`Permit 2800501`, 2024-12-31 to 2026-08-17). Flat valley floor (`max 1.3%` slope -> no ECPA trigger). `54.6 ft` to Napa River (`Significant Stream`) vs `65 ft` County setback, **but 100% inside incorporated City of St. Helena** (City riparian rules & Region 2 `R2-2017-0033` for `114.681 ac` apply). |
| `027-450-033-000` | `1673 St. Helena Hwy` | Pestoni Brothers winery/vineyard | 8.87 | 3.425 | `AP` zone, flat valley floor (`max 1.1%` slope -> no ECPA trigger). Vineyard is `20.7 ft` from Bale Slough tributary vs `45 ft` setback, **but 1993 aerials confirm pre-1993 planting (grandfathered pre-1991)** unless replanted post-1991 without compliance. |
| `049-050-018-000` | `3216 Vichy Ave` | Greg Kelley / NRWS HQ (7 waste entities) | 2.65 | 0.0 | `RC`-zoned residential/rural parcel (`GW Deficient Area`, `18.3 ft` to Sarco Creek Significant Stream) serving as registered HQ for 7 waste entities down the block from Pedroza's `3149 Vichy Ave` — audit `NCC § 18.104.090` home-occupation/commercial use compliance. |
| `039-390-007-000` | `4084 Silverado Trl` | Bianco Winegrowing / Michael Wolf | 3.29 | 0.0 | `AP`-zoned parcel with `0.0 ac` mapped vineyard serving as base for **Bianco Winegrowing (`Permit 2800475`, 457 CalAgPermits records)** — audit `NCC § 18.16.030` commercial ag-contractor yard / pesticide storage permit compliance. |
| `057-110-025-000` | `600 Tower Rd` | Valley Recycling / NRWS / Murray Worm Farm | 8.65 | 0.0 | `GI:AC` Heavy Industrial parcel (`LU 412`) directly abutting **Fagan Creek (`Significant Stream`, `0.0 ft`)** — audit Industrial General Permit (IGP) SMARTS stormwater compliance & CalRecycle SWIS history. |

---

## Grade-C Clean / No-GIS-Violation Parcels (14 Parcels)

All 14 remaining parcels were verified live in Napa County GIS (`Parcels_Public`, `Agriculture_Public`, `Erosion_Control_Plans_public`, `Streams_NapaCounty_Public`, `Zoning`, `Major_Basins`, `Domestic_Water_Drainage`) and show **no GIS ECPA, stream-setback, Milliken watershed, or Region 5 SVWQC violations**:
- **Flat/Under-Threshold Vineyard Parcels (2):** `027-100-022-000` (`1340 Whitehall Ln`, Pestoni, `1.201 ac` vines, max slope `2.0%`, `343.9 ft` to stream); `039-320-004-000` (`1784 Monticello Rd`, Bazan, `1.396 ac` vines, max slope `4.7%` — just under 5% trigger, no mapped stream within 60 m).
- **Non-Vineyard Residential / Commercial / Industrial Entity Parcels (12):** `061-161-011-000` (`150 Silverado Springs Dr`, AP Advisors Group LLC), `058-320-002-000` (`4484 Hess Dr`, 1207 Coombs St LLC), `061-101-001-000` (`520 Westgate Dr`, 1200 Jefferson St LLC), `035-521-003-000` (`10 Hahnemann Ln`, Vinedos AP LLC), `007-053-009-000` (`11 Corbett Ct`, Murray), `044-220-019-000` (`513 Lincoln Ave`, Murray), `060-320-005-000` (`1600 Atlas Peak Rd #480`, Murray), `035-480-007-000` (`4435 Solano Ave`, Flores/Pearls), `057-290-010-000` (`65 Sheehy Ct`, Ben Martinez), `004-201-024-000` (`2405 Laurel St`, Grand Crew), `046-113-013-000` (`247 Saffron Ct`, Heritage), `006-296-017-000` (`1660 King Ave`, Lamoreaux candidate).

---

## Basin, Milliken Watershed & Water Board Summary

- **Region 5 SVWQC ILRP:** All 24 parcels lie 100% inside the **Napa River Watershed (SF Bay RWQCB Region 2)**; **0 parcels** fall in Region 5 / Putah Creek / Lake Berryessa (`0` SVWQC member/non-member hits).
- **Milliken Domestic Water Drainage:** **0 of 24 parcels** intersect Napa County's `Domestic_Water_Drainage` (Milliken Reservoir) polygon.
- **SF Bay RWQCB Region 2 Order `R2-2017-0033` (`>= 5.0 ac` Vineyard Threshold):** **3 parcels** exceed 5.0 ac single-parcel threshold and require Region 2 CPRA enrollment verification: `009-120-065-000` (`114.681 ac`), `034-190-018-000` (`12.183 ac`), and `049-242-001-000` (`5.989 ac`).

---

## Artifacts Produced
- `/workspace/pedroza_canonical_code_inventory/E5_new_parcels_audit.csv` (24 rows, full GIS/slope/ECP/setback/Water Board/PUR/grade schema)
- `/workspace/pedroza_canonical_code_inventory/E5_NEW_PARCELS_AUDIT_REPORT_2026-12-18.md` (this report)
- Historic OrthoImagery contact sheets saved under `/workspace/pedroza_canonical_code_inventory/aerials/e5_timelines/` (`061-140-016`, `049-242-001`, `034-190-018`, `027-450-033`)
