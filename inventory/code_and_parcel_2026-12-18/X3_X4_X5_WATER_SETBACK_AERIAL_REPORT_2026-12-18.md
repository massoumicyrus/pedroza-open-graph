# X3 / X4 / X5 — Water Board Enrollment, Stream Setbacks & Historic Aerial Audit
**Date:** December 18, 2026 · **Scope:** All 37 Active Network Parcels (29 Canonical + 8 Newly Discovered)
**CRS:** EPSG:3310 (NAD83 / California Albers, exact meter/foot overlay) · **QA Standard:** Red-Team Verified (QA #1–#8 Applied)

---

## Executive Verdict

1. **X3 — Region 5 ILRP Non-Enrollment (Grade A — 32.56 Acres of Active Vineyards):** Live public Sacramento Valley Water Quality Coalition (**SVWQC**) GIS databases prove that **all three Region 5 Central Valley vineyard parcels** in the network are **UNENROLLED NON-MEMBERS** under Central Valley RWQCB Order No. R5-2014-0030-R1:
   - **`032-120-027` (4310 Atlas Peak Rd — Mori, 14.842 ac vines):** Listed in `SVWQC_NonMemberParcels_2024_APPLET` (OBJECTID `1339552`, APN `032120027000`); **0 hits** in `July2025_MemberParcels` and `SVWQC_parcel_memberparcels_APPLET_v2`.
   - **`032-120-032` (4300 Atlas Peak Rd — Mori, 12.114 ac vines):** Listed in `SVWQC_NonMemberParcels_2024_APPLET` (OBJECTID `1339548`, retired APN `032120015000`); **0 hits** in both member layers.
   - **`032-160-089` (4110 Atlas Peak Rd — Pedroza / Vinedos AP, 5.604 ac vines):** Listed in `SVWQC_NonMemberParcels_2024_APPLET` (OBJECTID `1339644`, prior APN `032160079000`); **0 hits** in both member layers.
2. **X3 — Region 2 Vineyard General Permit (Order No. R2-2017-0033):** Six network vineyard parcels in the Napa River Basin exceed the 5-acre single-parcel enrollment threshold: `032-160-084` (La Fe, 16.414 ac; 99.3% Region 2 / 0.7% Region 5), `032-550-013` (25.937 ac), `032-550-022` (7.203 ac), `032-550-023` (10.974 ac), `032-550-024` (29.009 ac), and `047-280-022` (1190 Bayview Ave, 7.675 ac). **No public parcel-level enrollee lookup is available as of 2026-12-18** (GeoTracker public API returned HTTP 403 Cloudflare; CIWQS RegulatedFacility returned 0 named hits for the owners/LLCs). Targeted CPRAs to SF Bay RWQCB Region 2 (Vineyard Program) are required to verify GeoTracker NOIs, Verified Farm Plans, and Annual Reports.
3. **X3 — Milliken Reservoir Drinking-Water Watershed (City of Napa Utilities Standing):** **17 of the 37 parcels** (6 PEDROZA / Vinedos AP + 11 READ / Circle R) — totaling **1,558.50 acres** and **89.74 acres of active vineyards** (**29.70 acres outside any mapped ECP**) — lie inside Napa County's **Milliken Reservoir Sensitive Domestic Water Supply Drainage (`NCC § 18.108.027`)**. All 17 parcels sit 6,273–14,795 ft upstream of Milliken Reservoir (outside the 200-ft reservoir bank setback), triggering **70% retention of June 16, 1993 tree canopy (`§ 18.108.027(B)`)**, **April 1–Sept 1 / Oct 1 winter shutdown with 7-day City of Napa Utilities notice (`§ 18.108.027(C)`)**, and **mandatory 21-day City of Napa Utilities notice on every ECP (`§ 18.108.027(E)`)**.
4. **X4 — Exact L2 Vine-Removal Exposure Inside Required Stream Setbacks (`NCC § 18.108.025(B)(1)`):** **0.7269 acres** of mapped vineyards sit inside the legally required slope-based stream setbacks across **3 encroaching parcels**:
   - **`046-351-011` (2110 Penny Ln — Flores / Thriving Vineyards):** **0.6587 acres** inside the 55-ft Kreuse Creek setback (13.1 ft from Significant Stream centerline; 13.2% USGS 3DEP slope; 0.1185 ac even inside 35 ft). **Grade A** (1993–2005 aerials prove vines were planted 2005–2011, NOT pre-1991).
   - **`032-120-032` (4300 Atlas Peak Rd — Mori):** **0.0460 acres** inside the 65-ft Capell Creek tributary setback (54.0 ft from stream; 22.4% USGS 3DEP slope; 70.3 ft from Significant Stream). **Grade A**.
   - **`032-550-013` (Circle R Ranch — Read):** **0.0222 acres** inside the 55-ft Milliken Creek tributary setback (46.6 ft from stream; 5.4% USGS 3DEP slope; 0.2054 ac inside 65 ft if local bank slope exceeds 15%). **Grade A** (central/south unpermitted blocks planted 2011–2018 inside Milliken Reservoir drainage).
   - **`032-160-084` (La Fe — Vinedos AP):** Confirmed **1,303.6 ft** from nearest mapped stream — **0.0000 acres** setback encroachment (confirms red-team correction).
5. **X5 — Historic Aerial Planting Dates (1993–2025 Napa County OrthoImagery) & Red-Team Verdicts:**
   - **`049-010-037` (2119 Monticello Rd — PEDROZA unit, 2024 Form 700):** **GRADE A UNPERMITTED HILLSIDE VINEYARD.** 1993 aerial shows 100% unplanted hillside; 2002 aerial shows fresh bare grading; 2005–2025 show 2.718 ac planted vines; USGS 3DEP proves **15/16 sample points >=5% slope** (min 4.53%, mean **8.10%**, max **14.56%**) with **zero ECP**. MST domestic-well irrigation (`WCR1999-005447`) remains **Grade B** pending proof that the well irrigates the vines.
   - **`032-550-013` & `032-550-022` (Read — 21.926 ac & 7.203 ac outside ECP):** **NOT pre-1991 grandfathered.** 1993, 2002, 2005, and 2011 aerials show the `032-550-022` blocks and central/south `032-550-013` blocks as bare pasture; vineyard rows appear between **2011 and 2018**.
   - **`049-250-009` (3149 Vichy Ave — PEDROZA):** **100% post-2014.** Zero vines and no center-north building on 2002–2014 aerials; new building built 2018–2021; vineyard rows appear 2018–2021; 2025 grading matches Accela `E25-00054` (Feb 14, 2025, 3 stream-protection conditions) inside 100% MST.
   - **`046-351-011` (2110 Penny Ln — Flores):** **Planted 2005–2011** (unplanted 1993–2005); USGS 3DEP vine slope **mean 6.81%, max 16.61% (7/12 pts >=5%)**. Kreuse Creek setback encroachment upgraded to **Grade A**; out-of-ECP (1.129 ac) and domestic-well irrigation (`WCR1999-005791`) kept **Grade B** pending PBES ECP file & well-use proof.
   - **`047-280-022` (1190 Bayview Ave — Flores):** **Planted 1993–2002** (unplanted 1993); USGS 3DEP vine slope **mean 7.18%, max 13.61% (9/16 pts >=5%)**; new SE barn constructed 2018–2021. Kept **Grade B** pending PBES ECP file & well-use proof.
   - **`032-160-089` (4110 Atlas Peak Rd — PEDROZA):** Reconciled to **0.732 ac** outside ECP (live EPSG:3310, out of 5.604 ac total); planted **1993–2002** (post-1991, pre-Pedroza — confirms <=2014); "zero Accela" dropped as a violation.
   - **`032-120-027` (4310 Atlas Peak Rd — Mori):** Mature U-shaped vineyard **already planted in 1993** (pre-1993 grandfathered, replanted under `P05-0103`); 0.771 ac edge difference downgraded to **Grade B/C** sliver, while Region 5 ILRP non-enrollment remains **Grade A**.
   - **Ponds Red-Team Verdict (`032-550-022`, `032-120-032`, `032-550-015`):** Absence of eWRIMS alone is NOT a violation (well-fed off-stream ponds need no SWRCB right). `032-550-022` pond is **ON-STREAM (0.0 ft to mapped stream, 28.2 ft to Significant Stream)** and pre-1993 (eWRIMS `S022157` Inactive, `L032118` Livestock-only → **Grade B** pending SWRCB & CDFW `§ 1602` CPRA). `032-120-032` pond is **OFF-STREAM (430.2 ft from stream)** and pre-1993 (**Grade B/C** lead unless surface-fed). `032-550-015` has no mapped Water_Bodies polygon or excavated dam on 1993–2021 aerials (**dropped as violation**). No CA DSOD jurisdictional dam or public CDFW `§ 1602` EPIMS record was found for any of the three ponds as of 2026-12-18.

---

## 1. Codified Legal Framework Verified (Municode Live Pull 2026-12-18)

### A. Stream Setbacks — `NCC § 18.108.025(B)(1)` (Supplement 49 Update 1)
No land clearing, earthmoving, or new agricultural uses may occur within the following minimum setbacks measured from the **top of bank** on both sides of the stream:

| Slope (%) | Required Setback |
|---|---|
| `< 1%` | **35 feet** |
| `1–5%` | **45 feet** |
| `5–15%` | **55 feet** |
| `15–30%` | **65 feet** |
| `30–40%` | **85 feet** |
| `40–50%` | **105 feet** |
| `50–60%` | **125 feet** |
| `60–70%` | **150 feet** |

- **Ephemeral/intermittent streams** not meeting `§ 18.108.030` criteria: **35-foot minimum setback** (added by 2019 WQTPO, Ord. 1438).
- **Resolution No. 94-19 Significant Streams (`§ 18.108.025(B)(4)`):** Greater of the slope-table setback OR the **vegetation outboard dripline**.
- **Replanting exemption (`§ 18.108.025(B)(2)(b)`):** Applies ONLY to *existing legally planted* vineyards replanted in the exact same footprint with no Building Code Appendix J grading permit.

### B. Municipal Reservoir Drainages — `NCC § 18.108.027` (Amended by 2019 WQTPO, Ord. No. 1438 § 5, eff. May 10, 2019)
Applies to all **Sensitive Domestic Water Supply Drainages** (including **Milliken Reservoir**, owned by **City of Napa Utilities**):
- **70% Tree Canopy Retention (`§ 18.108.027(B)`):** Minimum **70% of June 16, 1993 tree canopy** (increased from 60% by Ord. 1438) must be maintained.
- **Winter Shut-Down (`§ 18.108.027(C)`):** Earth-disturbing activities limited to **April 1–Sept 1** (or Oct 1 with NPDES); **7 calendar days prior written notice to City of Napa Utilities** required before any grading extension.
- **Mandatory 21-Day Water Purveyor Notice (`§ 18.108.027(E)`):** PBES must send every ECP filed in the drainage to City of Napa Utilities with 21 days to respond; credible evidence of **>1% individual** or **>10% cumulative** sediment/pollutant increase blocks administrative approval and forces a **Planning Commission public hearing and Use Permit**.
- **Reservoir Bank Setback:** 500 ft from Kimball/Bell Canyon Reservoirs; **200 ft** from Milliken Reservoir top-of-bank.

---

## 2. X3 — Milliken Reservoir Watershed Roster (17 Parcels — 1,558.50 Acres)

| APN | Unit | Parcel Ac | GIS Vines (Ac) | Out-of-ECP (Ac) | Milliken % | Dist to Milliken (ft) | QA / Status |
|---|---|---:|---:|---:|---:|---:|---|
| `032-160-072` | PEDROZA (Vinedos AP) | 43.19 | 0.000 | 0.000 | 100.0% | 6,272.6 | Clear (watershed roster) |
| `032-160-084` | PEDROZA (Vinedos AP — La Fe) | 150.77 | 16.414 | 0.444 | 99.3% | 10,607.4 | R2 >=5 ac (CPRA needed); post-2019 WQTPO |
| `032-160-085` | PEDROZA (Vinedos AP) | 24.30 | 0.031 | 0.001 | 100.0% | 11,528.2 | Sliver / watershed roster |
| `032-160-086` | PEDROZA (Vinedos AP) | 42.79 | 0.080 | 0.018 | 100.0% | 10,476.6 | Sliver / watershed roster |
| `032-160-087` | PEDROZA (Vinedos AP) | 65.97 | 0.089 | 0.000 | 100.0% | 9,559.5 | Sliver / watershed roster |
| `032-160-088` | PEDROZA (Vinedos AP) | 62.37 | 0.000 | 0.000 | 100.0% | 7,733.7 | Clear (watershed roster) |
| `032-550-013` | READ (Circle R) | 310.15 | 25.937 | 21.926 | 100.0% | 11,628.1 | **Grade A** L2 setback (0.0222 ac) + post-2011 vines; R2 CPRA |
| `032-550-014` | READ (Circle R) | 21.34 | 0.000 | 0.000 | 100.0% | 14,647.7 | **QA #1 CLEAR** (deleted from violation counts; PBES typo) |
| `032-550-015` | READ (Circle R) | 23.56 | 0.000 | 0.000 | 100.0% | 14,326.4 | **QA #4 DROP** pond violation (no dam on 1993–2021 aerials) |
| `032-550-016` | READ (Circle R) | 30.39 | 0.000 | 0.000 | 100.0% | 13,579.3 | Clear (watershed roster) |
| `032-550-017` | READ (Circle R) | 21.26 | 0.000 | 0.000 | 100.0% | 12,961.3 | Clear (watershed roster) |
| `032-550-020` | READ (Circle R) | 116.85 | 0.000 | 0.000 | 72.3% | 14,794.9 | Clear (watershed roster) |
| `032-550-021` | READ (Circle R) | 206.29 | 0.000 | 0.000 | 100.0% | 13,309.9 | Clear (watershed roster) |
| `032-550-022` | READ (Circle R — 3683 Atlas Peak) | 85.05 | 7.203 | 7.203 | 100.0% | 12,130.6 | **Grade A** post-2011 vines; **Grade B** on-stream pond & R2 CPRA |
| `032-550-023` | READ (Rocking R — 3681 Atlas Peak) | 44.87 | 10.974 | 0.038 | 100.0% | 11,135.0 | R2 >=5 ac (CPRA needed) |
| `032-550-024` | READ (Circle R — 3675 Atlas Peak) | 313.98 | 29.009 | 0.092 | 100.0% | 9,418.7 | R2 >=5 ac (CPRA needed) |
| `032-550-025` | READ (Circle R) | 25.28 | 0.000 | 0.000 | 100.0% | 8,880.9 | **QA #5 CLEAR** (dropped <40 ac Williamson Act claim) |

---

## 3. X4 — Exact L2 Vine-Removal Acreage Inside Stream Setbacks (EPSG:3310)

| APN | Unit | GIS Vines (Ac) | Min Dist to Stream (ft) | Min Dist to Sig. Stream (ft) | USGS 3DEP Slope (%) | Required Setback (ft) | **L2 Removal Ac (at Req)** | L2 @ 35 ft | L2 @ 65 ft | Grade |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `046-351-011` | FLORES (2110 Penny Ln) | 3.502 | **13.1** | **13.1** (Kreuse Cr.) | 13.2% | 55 ft | **0.6587** | 0.1185 | 0.9364 | **A** |
| `032-120-032` | MORI (4300 Atlas Peak) | 12.114 | **54.0** | 70.3 (Capell Cr. trib) | 22.4% | 65 ft | **0.0460** | 0.0000 | 0.0460 | **A** |
| `032-550-013` | READ (Circle R) | 25.937 | **46.6** | 558.6 (Milliken trib) | 5.4% | 55 ft | **0.0222** | 0.0000 | 0.2054 | **A** |
| `032-550-022` | READ (3683 Atlas Peak) | 7.203 | 70.6 | 811.6 | 1.9% | 45 ft | 0.0000 | 0.0000 | 0.0000 | Clear |
| `047-280-022` | FLORES (1190 Bayview Ave) | 7.675 | 222.2 | 774.6 | 12.9% | 55 ft | 0.0000 | 0.0000 | 0.0000 | Clear |
| `049-010-037` | PEDROZA (2119 Monticello) | 2.718 | 228.7 | 228.7 | 15.8% | 65 ft | 0.0000 | 0.0000 | 0.0000 | Clear |
| `032-160-089` | PEDROZA (4110 Atlas Peak) | 5.604 | 281.4 | 367.9 | 59.9% | 125 ft | 0.0000 | 0.0000 | 0.0000 | Clear |
| `032-550-024` | READ (3675 Atlas Peak) | 29.009 | 321.2 | 335.2 | 36.0% | 85 ft | 0.0000 | 0.0000 | 0.0000 | Clear |
| `032-550-023` | READ (3681 Atlas Peak) | 10.974 | 395.2 | 395.2 | — | — | 0.0000 | 0.0000 | 0.0000 | Clear |
| `032-120-027` | MORI (4310 Atlas Peak) | 14.842 | 411.2 | — | — | — | 0.0000 | 0.0000 | 0.0000 | Clear |
| `032-160-084` | PEDROZA (La Fe) | 16.414 | **1,303.6** | 1,303.6 | — | — | **0.0000** | 0.0000 | 0.0000 | Clear |
| **TOTAL** | **All 14 Mapped Vine APNs** | **136.192** | — | — | — | — | **0.7269 ac** | **0.1185 ac** | **1.1878 ac** | — |

---

## 4. QA Reconciliation Notes (QA #1–#8 Applied)
- **QA #1 (`032-550-014`):** Removed from all violation counts (`CE26-00291` was a PBES APN typo; 0.000 mapped vines, 0 ECPs).
- **QA #2 (`049-010-037`):** Attributed to **PEDROZA** unit (per his 2024 Form 700), not Flores. Unpermitted hillside vineyard (cleared ~2002, planted by 2005, mean slope 8.10%, 15/16 pts >=5%, zero ECP) is **Grade A**; MST domestic-well irrigation (`WCR1999-005447`) is **Grade B** pending proof the well irrigates the vines.
- **QA #3 (`032-160-089`):** Reconciled to **0.732 ac** outside ECP (live EPSG:3310 `Agriculture_Public` minus `Erosion_Control_Plans_public`, replacing earlier 0.54 ac estimate); vines planted **1993–2002** (pre-Pedroza, confirming <=2014); "zero Accela" dropped as a violation.
- **QA #4 (Ponds):** `032-550-022` is **on-stream (0.0 ft)** & pre-1993 (Grade B pending SWRCB & CDFW `§ 1602` CPRA); `032-120-032` is **off-stream (430.2 ft)** & pre-1993 (Grade B/C lead); `032-550-015` dropped (no dam on 1993–2021 aerials).
- **QA #5 (`032-550-025`):** Dropped `Gov. Code § 51222` (<40 ac Williamson Act) because Read's contiguous holding exceeds 40 acres.
- **QA #6 (`032-120-032` / `P25-00313`):** Reconciled Accela live status `"Ready to Issue"` (Dec 18, 2026) vs prior `"approved Jan 8, 2026"` note — PBES cleared the application to `Ready to Issue` (still not issued), while July 13, 2025 clearing occurred 6 months prior.
- **QA #7 (`046-351-011` & `047-280-022`):** Both verified >5% slope by USGS 3DEP and post-1991 by Napa OrthoImagery. Penny Ln Kreuse Creek setback encroachment (0.6587 ac) is **Grade A**; out-of-ECP and domestic-well irrigation claims remain **Grade B** pending PBES ECP file & well-use proof.
- **QA #8:** All findings cite primary source records directly with zero bare internal IDs.

---

## 5. Immediate CPRA Queue Generated by X3/X4/X5
1. **SF Bay RWQCB Region 2 (Vineyard Program — Order R2-2017-0033):** Request GeoTracker NOI, Verified Farm Plan, and Annual Reports for `032-160-084`, `032-550-013`, `032-550-022`, `032-550-023`, `032-550-024`, and `047-280-022`.
2. **CVRWQCB Region 5 (Central Valley ILRP — Order R5-2014-0030-R1):** Confirm zero individual WDR/NOI enrollment for SVWQC non-members `032-120-027`, `032-120-032`, and `032-160-089`.
3. **City of Napa Utilities (Milliken Reservoir Purveyor):** Request all `NCC § 18.108.027(C)/(E)` 21-day ECP notices and 7-day winter grading notices received from Napa PBES for Circle R / Vinedos AP (`P06-01508`, `032-160-084`, `032-550-013`, `032-550-022`).
4. **SWRCB Division of Water Rights & CDFW (`§ 1602`):** Request water-source/diversion inspection records and any Lake & Streambed Alteration notifications for the on-stream pond on `032-550-022` (`S022157` / `L032118`).
