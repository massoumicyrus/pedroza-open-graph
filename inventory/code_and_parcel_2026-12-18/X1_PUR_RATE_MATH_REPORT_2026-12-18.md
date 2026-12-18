# X1 — PESTICIDE RATE, CA DPR/EPA LABEL-MAX & CIRCLE R RECONCILIATION AUDIT
**Date:** 2026-12-18 · **Audit Track:** X1 (Network Land, Code & Regulatory Audit)  
**Primary Sources:** Napa County Agricultural Commissioner official NextRequest releases #26-2025 (26-2025_All_Ag_PURs.xlsx, 252,204 rows; 26-2025_CalAgdata.xlsx, 39,915 rows), #26-1808 (Heritage/Pearls/Vinedresser OpID & PUR releases), #26-2138 (Vinedos AP LLC PUR & OpID releases); Napa County GIS Vineyard layer (live_gis_verification.json / deep_sweep_raw.json); and 18 official US EPA / manufacturer pesticide labels (www3.epa.gov/pesticides/chem_search/ppls/ and Gowan/BASF/Syngenta current labels, pulled 2026-12-18).  
**Companion Data File:** X1_pur_audit.csv (all 1,264 network-site PUR rows with exact normalized rates at reported treated acres and GIS acres, label maximums, and violation flags).

---

## 1. EXECUTIVE SUMMARY

Across **1,264 Pesticide Use Reports (PURs)** filed on network parcels by the 9 target operators (2800140 Pearls, 2800201 Heritage, 2800475 Bianco, 2800501 T & M, 2800810 Vinedresser, 2800232 Grand Crew, 2800599 Flores Family Estates, 2800650 Vinedos AP LLC, 2800945 Gandona) plus **4 additional permits discovered on the exact same network parcels** (2800981 Michael Wolf / Bianco on Circle R, 2801013 Bazan on 2119 Monticello, 2800788 Renteria on 1190 Bayview, 2800994 John Derr on 4310 Atlas Peak):

- **49 Grade-A single-application over-label violations at the operator's OWN reported acres** (CA Food & Agr. Code § 12973 — strict-liability use in conflict with registered labeling) — zero GIS assumptions required.
- **47 single-application over-label hits at GIS vine acres** (including **87 network PURs** where Treated Amount physically exceeds Napa County GIS mapped vine acreage).
- **91 PURs reported at exactly 99.5%–100.5% of the EPA label maximum** (strong indicator of back-calculated paperwork: Pearls 26, Bianco 16, Heritage 15).
- **Circle R Ranch (032-550-013..024, 73.221 GIS vine acres):** In **2025**, Bianco (45.0 ac) + Pearls (29.3 ac) = 74.3 ac (near 1:1 ranch-wide). In **2026**, Bianco jumped +30.0 ac to **75.0 ac** (max single spray **74.03 ac > entire 73.221-ac GIS ranch**), while Pearls' 2025 29.3 ac Circle R permit was revised and re-issued in CalAgData through **April 8, 2026** — creating a **104.3 ac registered overlap vs. 73.221 ac GIS (+31.08 ac, 142.4%)**. And if Pearls' Site 7E-2 is confined to 032-550-022 (7.203 Napa GIS / 7.11 Muse GIS ac), every 2025 fungicide spray (Pristine, Cevya, Quintec, Inspire Super, Nordox) is **4.12x over the single-application max** (and exceeds the **annual seasonal max** for Pristine, Cevya, and Inspire Super in a single spray).
- **Vinedos AP LLC (2800650) / Heritage (36874) Torino sprays on La Fe (032-160-084), June 10–11, 2026:** Two passes **1 hour apart** (8:00 PM–2:00 AM on 14.0 ac, then 3:00 AM–7:00 AM on 6.3 ac), **BOTH at 6.000 oz/ac** (**1.76x** the EPA-verified 3.4 oz/ac single-application max). Pass 2 (6.3 ac, matching Las Damas's exact reported acreage) creates an unavoidable dilemma: **either** a combined 8.70 oz/ac (7.42 oz/ac GIS) overdose on La Fe in 11 hours (violating single-app max, 14-day retreatment interval, AND 6.8 oz/ac annual cap), **or** a 6.00–6.75 oz/ac over-label spray on Las Damas (032-160-089) falsely reported under Vinedos AP's La Fe permit (FAC § 12992 / 3 CCR § 6627).
- **Bianco (2800475) Jan 22, 2025 Circle R tank-mix (1.11 ac reported):** Four herbicides simultaneously **1.82x–3.82x over EPA max** (Fusilade DX 91.79 oz/ac vs 24, GoalTender 244.77 oz/ac vs 64, Surmise 5 122.37 oz/ac vs 41, Prowl H2O 11.49 qt/ac vs 6.3). Forensic division reveals every single chemical quantity equals **4.25 acres at standard label rates** (101.89/24 = 4.245, 271.69/64 = 4.245, 135.83/32 = 4.245, 12.75/3 = 4.25) — proving either a catastrophic 3.8x overdose (FAC § 12973) OR a falsified 1.11 ac treated-area PUR (FAC § 12992 / 3 CCR § 6627).

---

## 2. VERIFIED OFFICIAL EPA / CA DPR LABEL MAXIMUMS (WINE GRAPES — CROP SUBGROUP 13-07F)

Every limit below was extracted verbatim from official US EPA / manufacturer PDF labels pulled 2026-12-18:

| Product (EPA Reg. Prefix) | Active Ingredient | Single-App Max (Grapes) | Annual Seasonal Max (Grapes) | Min Retreatment Interval | Official Label Source |
|---|---|---:|---:|---:|---|
| **Torino Fungicide** (8033-103) | Cyflufenamid | **3.4 fl oz/ac** | **6.8 fl oz/ac** (2 apps) | 14 days | Gowan/EPA torino_8033-103-10163_02-r0523epa_.pdf (May 2023), p. 6 |
| **Pristine Fungicide** (7969-199) | Pyraclostrobin + Boscalid | **23.0 oz/ac** | **69.0 oz/ac** | 10 days | EPA 007969-00199-20221130.pdf (Subgroup 13-07F) |
| **Cevya Fungicide** (7969-407) | Mefentrifluconazole | **5.0 fl oz/ac** | **15.0 fl oz/ac** (3 apps) | 14 days | EPA 007969-00407-20230112.pdf (Grapes, Wine, p. 14) |
| **Quintec Fungicide** (33906-26) | Quinoxyfen | **6.6 fl oz/ac** | **33.0 fl oz/ac** (5 apps) | 14–21 days | Gowan/EPA quintec_33906-26-10163_02-r0423epa.pdf |
| **Inspire Super** (100-1317) | Difenoconazole + Cyprodinil | **20.0 fl oz/ac** | **80.0 fl oz/ac** | 10–14 days | EPA 000100-01317-20191219.pdf |
| **Nordox 75 WG** (48142-4) | Cuprous oxide (75% Cu) | **1.25 lb/ac** | Label-limited Cu | 4–10 days | EPA 048142-00004-20071207.pdf |
| **Prolivo 300SC** (71512-24) | Pyriofenone | **5.0 fl oz/ac** | **20.0 fl oz/ac** (4 apps) | 14 days | EPA 071512-00024-20261029.pdf |
| **Vivando Fungicide** (7969-284) | Metrafenone | **15.4 fl oz/ac** | **46.2 fl oz/ac** (3 apps) | 14 days | EPA 007969-00284-20231214.pdf (Subgroup 13-07F) |
| **GF-120 NF Fruit Fly Bait** (62719-498) | Spinosad | **20.0 fl oz/ac** | N/A | 7 days | EPA 062719-00498-20110127.pdf, p. 10 |
| **Fusilade DX** (100-1070) | Fluazifop-P-butyl | **24.0 fl oz/ac** | **72.0 fl oz/ac** | 14 days | EPA 000100-01070-20150814.pdf (Grapes) |
| **GoalTender** (92894-3) | Oxyfluorfen (4 lb/gal) | **64.0 fl oz/ac** (4 pt; dormant 48 oz; CA non-dormant 16 oz) | **64.0 fl oz/ac** (dormant/grape) | 30 days | EPA 092894-00003-20230509.pdf |
| **Prowl H2O** (241-418) | Pendimethalin | **6.3 qt/ac** (201.6 fl oz) | **6.3 qt/ac** (201.6 fl oz) | 30 days | EPA 000241-00418-20240925.pdf |
| **Surmise 5 / ALB 2048** (42750-401) | Glufosinate-ammonium (4.6 lb/gal) | **41.0 fl oz/ac** | **123.0 fl oz/ac** (3 apps) | 14 days | EPA 042750-00401-20220323.pdf (Tree, Vine & Berry) |
| **Lifeline Herbicide** (70506-310) | Glufosinate-ammonium | **82.0 fl oz/ac** | **246.0 fl oz/ac** | 14 days | EPA 070506-00310-20260915.pdf |
| **Alion Herbicide** (264-1106) | Indaziflam | **5.0 fl oz/ac** (CA std; up to 6.5 on >=1% OM) | **5.0–6.5 fl oz/ac** | 90 days | EPA 000264-01106-20250519.pdf |
| **PureSpray Green** (69526-9) | Mineral oil | **2.0 gal/ac** | N/A | 10–14 days | EPA 069526-00009-20210329.pdf (Grapes) |
| **Roundup PowerMax** (524-549) | Glyphosate | **105.6 fl oz/ac** (3.3 qt) | **169.6 fl oz/ac** (5.3 qt) | N/A | EPA 000524-00549-20230406.pdf |

---

## 3. PRIORITY FOCUS #1 — CIRCLE R RANCH-WIDE RECONCILIATION (2022–2026) & PEARLS 032-550-022 DILEMMA

### 3A. Ranch-Wide Acreage Reconciliation (All Read Circle R Parcels: 032-550-013..025 = 73.221 GIS Vine Acres)
Napa County GIS maps vines on four of the eleven Read Circle R / Foss Valley / Rocking R parcels: 032-550-013 (25.937 ac), 032-550-022 (7.203 ac Napa GIS; 7.11 ac Muse block GIS), 032-550-023 (10.974 ac), and 032-550-024 (29.107 ac) = **73.221 ac total**.

| Year | Operator(s) Reporting on Circle R (3683 Atlas Peak Rd) | Site ID | PUR Count | Reported Planted Ac | Max Single-Spray Treated Ac | Combined Ranch Planted Ac | Delta vs. 73.221 GIS Ac |
|---|---|---|---:|---:|---:|---:|---:|
| **2022** | 2800981 Michael Wolf Vineyard Services | 7E-1 | 62 | 55.00 | 54.46 | **55.00** | -18.22 |
| **2023** | 2800981 Michael Wolf (43–53 ac) + 2800140 Pearls (7.0 ac) | 7E-1, 7E-2 | 46 | 50.0–60.0 | 49.94 + 7.00 | **50.00–60.00** | -13.22 to -23.22 |
| **2024** | 2800981 Michael Wolf / Bianco (45–48 ac) + 2800140 Pearls (29.3 ac) | 7E-1, 7E-2 | 63 | 45.0–48.0 + 29.3 | 44.57 + 19.05 | **74.30–77.30** | **+1.08 to +4.08** |
| **2025** | 2800475 Bianco Winegrowing (45.0 ac) + 2800140 Pearls (29.3 ac) | 7E-1, 7E-2 | 106 | 45.0 + 29.3 | 44.59 + 29.30 = 73.89 | **74.30** | **+1.08** *(near 1:1 ranch-wide)* |
| **2026** | 2800475 Bianco Winegrowing (**jumped +30.0 ac on Jan 12, 2026 to 75.0 ac**) + 2800140 Pearls (**0 PURs in 2026, YET 2025 Circle R permit 29.3 ac revised/re-issued in CalAgData through Apr 8, 2026**) | 7E-1, 7E-2 | 81 (Bianco) | **75.0** (Bianco) + **29.3** (Pearls CalAgData active thru Apr 8, 2026) | **74.03** (Bianco alone > 73.221 GIS!) | **104.30 registered** / **75.00 PUR** | **+31.08 registered (142.4%)** / **+1.78 Bianco alone** |

### 3B. Pearls Farm Labor (2800140, Site 7E-2) — Exact Rate Math at 7.11 & 7.203 GIS Acres vs. 29.3 Reported Acres
Every single 2025 Pearls fungicide spray on Site 7E-2 (3683 Atlas Peak, APN 032-550-022) was reported at **exactly 100.00% of the EPA label maximum** on 29.3 ac. Evaluated against 032-550-022's mapped vineyard area (7.11 ac Muse block GIS / 7.203 ac Napa GIS), **every single spray exceeds the single-application max by 4.07x–4.12x**, and **Pristine, Cevya, and Inspire Super each breach their entire annual seasonal cap in a single application**:

| Date | Document# | Product (EPA Reg.) | Qty Used | Reported Treated Ac | Rate @ Reported Ac | EPA Single-App Max | EPA Annual Max | Rate @ 7.11 GIS Ac | Rate @ 7.203 GIS Ac | Multiple of Single-App Max (@ 7.11 ac) | Annual Cap Breached in 1 Spray? |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 2025-06-10 | WEB253588054 | **Pristine** (7969-199-AA) | 673.90 oz | 29.30 | **23.000 oz/ac** *(exact max)* | 23.0 oz/ac | 69.0 oz/ac | **94.782 oz/ac** | **93.558 oz/ac** | **4.12x** | **YES (1.37x annual cap)** |
| 2025-05-20 | WEB253577275 | **Cevya** (7969-407-AA) | 146.50 oz | 29.30 | **5.000 oz/ac** *(exact max)* | 5.0 oz/ac | 15.0 oz/ac | **20.605 oz/ac** | **20.339 oz/ac** | **4.12x** | **YES (1.37x annual cap)** |
| 2025-07-08 | WEB253592449 | **Quintec** (33906-26-AA-10163) | 193.38 oz | 29.30 | **6.600 oz/ac** *(exact max)* | 6.6 oz/ac | 33.0 oz/ac | **27.198 oz/ac** | **26.847 oz/ac** | **4.12x** | No (82.4% of annual cap in 1 spray) |
| 2025-07-22 | WEB253592450 | **Inspire Super** (100-1317-ZA) | 586.00 oz | 29.30 | **20.000 oz/ac** *(exact max)* | 20.0 oz/ac | 80.0 oz/ac | **82.419 oz/ac** | **81.355 oz/ac** | **4.12x** | **YES (1.03x annual cap)** |
| 2025-05-01 | WEB253577270 | **Nordox 75 WG** (48142-4-AA) | 36.625 lb | 29.30 | **1.250 lb/ac** *(exact max)* | 1.25 lb/ac | Label Cu | **5.151 lb/ac** | **5.085 lb/ac** | **4.12x** | N/A |
| 2024-08-15 | WEB243538085 | **Inspire Super** (100-1317-ZA, 2 rows: 205 + 381 oz) | 586.00 oz | 29.30 (10.25+19.05) | **20.000 oz/ac** *(exact max)* | 20.0 oz/ac | 80.0 oz/ac | **82.419 oz/ac** | **81.355 oz/ac** | **4.12x** | **YES (1.03x annual cap)** |
| 2024-07-05 | WEB243528872 | **Torino** (8033-103-AA-10163) | 97.02 oz | 16.17 | **6.000 oz/ac** *(OVER AT REPORTED!)* | 3.4 oz/ac | 6.8 oz/ac | **13.646 oz/ac** | **13.469 oz/ac** | **4.01x** *(1.76x even at reported!)* | **YES (2.01x annual cap)** |

**Red-Team Unavoidable Dilemma (Grade B for 2025 cross-parcel vs. Grade A for 2024 Torino & 2026 overlap):**
- **Best Innocent Explanation:** In 2025, Pearls' 29.3 ac (7E-2) and Bianco's 45.0 ac (7E-1) split Read's 4-parcel Circle R ranch (29.3 + 45.0 = 74.3 ≈ 73.22 GIS ac), and Pearls simply used Read's 3683 Atlas Peak (032-550-022) ranch address while actually farming ~29.3 acres spanning 032-550-024 (29.107 ac GIS — nearly identical to 29.3!) or -013, before handing those ~30 acres over to Bianco in 2026 (explaining Bianco's exact +30.0 ac jump from 45.0 to 75.0 ac on Jan 12, 2026).
- **What Survives & Defeats the Innocent Explanation:**
  1. **Even on Pearls' own 16.17 ac reported**, Pearls' 2024 Torino spray (WEB243528872) is **6.000 oz/ac (1.76x the 3.4 oz/ac label max — Grade A FAC § 12973)**.
  2. **In 2026**, Bianco ALONE reports 75.0 ac planted and **74.03 ac treated in a single spray** — exceeding the entire 73.221 ac GIS ranch — while Pearls revised/re-issued its 2025 Circle R permit in CalAgData through **Apr 8, 2026** (104.3 ac overlapping registrations).
  3. **If Pearls was spraying 032-550-022 alone (7.11 / 7.203 ac)**, every 2025 spray is a **4.12x illegal overdose (FAC § 12973)**; if Pearls was spraying 032-550-024 (29.107 ac, which has **only a Domestic-only well**), then Pearls misreported the Section/Site ID and 032-550-024's commercial vineyard operation is proven on state PUR records. **Defeating record to pull:** Napa Ag Commissioner Site Map for 2800140 / 7E-2 and 2800475 / 7E-1 (shows exact block polygons).

---

## 4. PRIORITY FOCUS #2 — HERITAGE / VINEDOS AP LLC TORINO SPRAYS ON LA FE (032-160-084), JUNE 10–11, 2026

| Document# | Permit / Applicator | Site ID / Name | Application Window | Qty Used | Reported Treated Ac | Rate @ Reported Ac | EPA Max (Single / Annual / Interval) | Ratio vs. Single-App Max |
|---|---|---|---|---:|---:|---:|---|---:|
| WEB2621185640 | 2800650 Vinedos AP LLC / Heritage (36874) | 7E-2 La Fe Vineyard (3681 Atlas Peak) | **2026-06-10 8:00 PM – 2026-06-11 2:00 AM** | **84.0 oz** | **14.0 ac** | **6.000 oz/ac** | 3.4 oz/ac / 6.8 oz/ac / 14 days | **1.76x (Grade A)** |
| WEB2621185674 | 2800650 Vinedos AP LLC / Heritage (36874) | 7E-2 La Fe Vineyard (3681 Atlas Peak) | **2026-06-11 3:00 AM – 7:00 AM** *(1 hr after Pass 1 ended; 7 hrs after start)* | **37.8 oz** | **6.3 ac** | **6.000 oz/ac** | 3.4 oz/ac / 6.8 oz/ac / 14 days | **1.76x (Grade A)** |

**Red-Team Unavoidable Dilemma (Grade A on BOTH horns):**
- **Independent Violation First:** Even standing completely alone, **BOTH** WEB2621185640 and WEB2621185674 violate FAC § 12973 at 6.000 oz/ac (**1.76x** the 3.4 oz/ac single-application max on the current May 2023 Gowan/EPA Torino label, 8033-103-10163).
- **Horn A (Pass 2 was a second pass on La Fe 032-160-084):** Total Torino applied to La Fe in **11 hours** = 84.0 + 37.8 = 121.8 oz = **8.700 oz/ac** on 14.0 reported acres (**7.420 oz/ac** on 16.414 GIS acres) — simultaneously violating: (1) the 3.4 oz/ac single-app max (**2.56x**), (2) the **14-day minimum retreatment interval** (1-hour gap), and (3) the **6.8 oz/ac annual seasonal limit** in a single night!
- **Horn B (Pass 2 was actually Las Damas 032-160-089, which Heritage reports at exactly 6.3 ac, GIS 5.604 ac):** Still a **Grade-A FAC § 12973 over-label spray** (6.000 oz/ac reported; **6.745 oz/ac** on Las Damas's 5.604 GIS acres = **1.98x** single-app max) **PLUS** a **false Site ID / Permit PUR filing** under FAC § 12992 and 3 CCR § 6627 (reporting a 4110 Atlas Peak / 032-160-089 spray under Vinedos AP LLC's 3681 Atlas Peak / La Fe permit).
- **Historical Pattern on La Fe:** Vinedresser (2800810, doc=14777524, 2024-06-28) sprayed Torino on La Fe at **95.2 oz / 14.0 ac = 6.800 oz/ac (2.00x max)**, and Heritage (2800201, doc=39, 2025-07-08) sprayed Torino on La Fe at **56.0 oz / 14.0 ac = 4.000 oz/ac (1.18x max)**. Three consecutive years, three operators, zero compliance with Torino's 3.4 oz/ac cap.

---

## 5. TOP GRADE A & GRADE B OVER-LABEL VIOLATIONS ACROSS THE ENTIRE NETWORK

| Finding ID | Grade | Operator (Permit #) | APN / Site | Date & Doc# | Product (EPA) | Reported Rate vs. EPA Max | GIS Rate (if worse) | Innocent Explanation & Defeating Record |
|---|---|---|---|---|---|---|---|---|
| NET-X1-032-550-022-PUR-01 | **A** | Bianco Winegrowing (2800475) | 032-550-013..024 Circle R | 2025-01-22 doc=25, 6, 197, 19 | **Fusilade DX, GoalTender, Surmise 5, Prowl H2O** (4-way tank mix on 1.11 ac) | **3.82x** (91.79 vs 24 oz), **3.82x** (244.77 vs 64 oz), **2.98x** (122.37 vs 41 oz), **1.82x** (11.49 vs 6.3 qt) | N/A (already 1.8x–3.8x over at reported ac) | *Innocent:* Clerical error entering 1.11 ac instead of 4.25 ac (all 4 quantities divide to exactly 4.25 ac). *Defeated:* Either FAC § 12973 3.8x overdose OR FAC § 12992 / 3 CCR § 6627 false PUR acreage. **Held:** Official PUR rows 25, 6, 197, 19. |
| NET-X1-032-160-084-PUR-02 | **A** | Vinedos AP LLC (2800650) / Heritage (36874) | 032-160-084 La Fe | 2026-06-10 & 06-11 WEB2621185640, WEB2621185674 | **Torino Fungicide** (8033-103-AA-10163) | **1.76x** (6.000 vs 3.4 oz/ac) on BOTH passes; **2.56x** combined (8.70 oz/ac) | 7.42 oz/ac combined on 16.414 GIS ac (or 6.75 oz/ac on Las Damas 5.604 GIS ac) | *Innocent:* Operator confused annual max (6.8) with single-app max (3.4) and misfiled Las Damas under La Fe. *Defeated:* FAC § 12973 is strict liability; misfiling site violates 3 CCR § 6627. **Held:** Official PURs + May 2023 EPA label. |
| NET-X1-046-351-011-PUR-03 | **A** | Pearls Farm Labor (2800140) | 046-351-011 2110 Penny Ln | 2025-07-01, 07-12, 07-30, 09-03 WEB253592444/443/442, WEB253600116 | **GF-120 NF Fruit Fly Bait** (62719-498-AA) | **22.20x** (222 oz / 0.5 ac = 444.0 vs 20.0 oz/ac) on **4 consecutive sprays** | 63.39 oz/ac (**3.17x**) even across entire 3.502 GIS vineyard | *Innocent:* Entered mL instead of fl oz (222 mL ≈ 7.5 fl oz). *Defeated:* Repeated 4 times across 3 months after correctly reporting 10 oz/0.5 ac = 20 oz/ac in 2023–2024; either 22.2x overdose (FAC § 12973) or 4 false PURs (3 CCR § 6627). **Held:** 8 official PURs. |
| NET-X1-032-550-022-PUR-04 | **A** | Bianco Winegrowing (2800475) | 032-550-013..024 Circle R | 2026-04-07 doc=32 | **Cevya Fungicide** (7969-407-AA) | **1.28x** (388.87 oz / 60.67 ac = 6.410 vs 5.0 oz/ac) | N/A (60.67 ac single block) | *Innocent:* Tank-mix rounding. *Defeated:* +28.2% over absolute EPA single-app ceiling across 60.67 acres; strict-liability FAC § 12973. **Held:** Official PUR doc=32 + EPA label. |
| NET-X1-MULTI-TORINO-05 | **A** | Flores Family Estates (2800599), Vinedresser (2800810), Pearls (2800140), Heritage (2800201), Bazan (2801013), Michael Wolf (2800981) | 046-351-011, 047-280-022, 032-160-084, 049-010-037, 032-550-*, 4016 Atlas Peak | 19 additional PURs (2022–2026): e.g. WEB263636001, WEB263635999, WEB263636003, 14777524, 14777614, WEB253587497, WEB243528872, doc=39, WEB263638452 | **Torino Fungicide** (8033-103-AA-10163) | **1.18x–2.00x** (4.000 to 6.802 vs 3.4 oz/ac) | Vinedresser La Amistad 14777614: **10.01 oz/ac (2.94x single / 1.47x annual)** on 2.718 GIS ac | *Innocent:* Industry confusion with 6.8 oz/ac annual limit. *Defeated:* Current May 2023 EPA label explicitly limits single app to 3.4 oz/ac; strict-liability FAC § 12973. **Held:** Official PURs + EPA label. |
| NET-X1-049-010-037-PUR-06 | **A** | Grand Crew (2800232) | 049-010-037 2119 Monticello | 2023-06-14 WEB233462681 & 2023-09-01 WEB233480237 | **Cevya** (7969-407) & **Quintec** (33906-26) | **1.20x** (6.00 vs 5.0 oz/ac) & **1.18x** (7.80 vs 6.6 oz/ac) | 5.52 & 7.17 oz/ac on 2.718 GIS ac | *Innocent:* None — both exceed absolute EPA single-app ceiling even on reported and GIS acres. **Held:** Official PURs + EPA labels. |
| NET-X1-GANDONA-PUR-07 | **A** | Gandona, Inc. (2800945) | 1535 Sage Canyon & 2841 Atlas Peak | 2023-05-31 WEB233458704 (3 rows) & 2025-04-29 WEB243521803 (Violation Permit = Yes) | **PureSpray Green** (69526-9-ZB) | **25.42x** (50.85 gal/ac), **24.93x** (49.87 gal/ac), **5.08x** (10.15 gal/ac) vs 2.0 gal/ac | N/A | *Innocent:* Reported diluted spray-water volume instead of oil product gallons. *Defeated:* Either 5x–25x overdose (FAC § 12973) or false PUR (3 CCR § 6627); WEB243521803 is ALREADY flagged Violation Permit = Yes. **Held:** Official PURs. |
| NET-X1-032-550-022-PUR-08 | **B** | Pearls Farm Labor (2800140) | 032-550-022 Circle R (7E-2) | 2025-05-01..07-22 WEB253577270/275, WEB253588054, WEB253592449/450 | **Pristine, Cevya, Quintec, Inspire Super, Nordox** | Exact 100.00% of label max on 29.3 ac | **4.12x single-app max** (7.11 ac) / **4.07x** (7.203 ac); breaches annual cap in 1 spray for Pristine, Cevya, Inspire Super | *Innocent:* Farmed 29.3 ac across Read's other Circle R parcels (032-550-024 = 29.11 ac). *Defeated by:* Pull Napa Ag Commissioner site map for 2800140 / 7E-2; if 032-550-022 only -> 4.12x overdose; if -024 -> proves commercial vines on Domestic-only well & 2026 CalAgData overlap with Bianco's 75 ac. |
| NET-X1-032-160-089-PUR-09 | **B** | Heritage (2800201) | 032-160-089 Las Damas (4110 Atlas Peak) | 2025–2026 (28 PURs; e.g. doc=30, 104, 129) | **Cevya, Prolivo, Inspire Super, Nordox** | Exact 100.00% of label max on 6.30 ac | **1.124x** over label max on 5.604 GIS ac (Cevya 5.62, Prolivo 5.62, Inspire Super 22.48) | *Innocent:* Row-end turnarounds or post-GIS replanting added 0.70 ac. *Defeated by:* 2026 aerial / PBES ECP block map; if actual vines = 5.604 ac, every exact-max spray is a +12.4% FAC § 12973 overdose. |
| NET-X1-049-010-037-PUR-10 | **B** | Heritage (2800201), Vinedresser (2800810), Bazan (2801013) | 049-010-037 2119 Monticello (Pedroza) | 2024–2026 (40 PURs) | **Torino, Cevya, Quintec, Inspire Super** | Reported 2.95–4.00 ac treated (4.50 ac planted) | **1.09x–2.94x** over label max on 2.718 GIS ac | *Innocent:* Adjacent parcel vines included. *Defeated by:* Parcel boundary GIS (049-010-037 has only 2.718 ac mapped vines); proves either over-label dosing or false acreage. |

---

## 6. SAME-PARCEL DUAL-OPERATOR OVERLAPS (FLAG d)

| APN / Location | Year | Overlapping Operators & Permits | Reported Planted Acres | Date Windows | Enforcement Significance |
|---|---|---|---:|---|---|
| 032-550-013..024 Circle R | **2023–2025** | 2800981 Michael Wolf / 2800475 Bianco (7E-1) **+** 2800140 Pearls (7E-2) | 45–53 + 7–29.3 = **74.3–77.3 ac** (2024–2025) | Concurrent spring–fall | 2025 near 1:1 ranch-wide (74.3 vs 73.22 GIS), but **2026 Bianco jumped to 75.0 ac (74.03 ac treated)** while Pearls' 29.3 ac CalAgData permit was revised/issued thru Apr 8, 2026 (**104.3 ac**). |
| 032-160-084 La Fe Vineyard | **2024** | 2800140 Pearls (7E-3, 5 PURs) **+** 2800810 Vinedresser (7E-3, 6 PURs) | 14.0 + 14.0 | Concurrent 2024 | Same block (7E-3, 14 ac) under two operators in 2024; Vinedresser sprayed Torino at 6.80 oz/ac (2.00x). |
| 032-160-084 La Fe Vineyard | **2026** | 2800201 Heritage (7E-3, 13 PURs) **+** 2800650 Vinedos AP LLC (7E-2, 2 PURs — applied by Heritage!) | 14.0 + 14.0 | Both active in 2026 (June 10–11 Torino under 2800650) | Split reporting across two permits for the exact same 14-acre vineyard masks cumulative seasonal totals unless joined by APN. |
| 049-010-037 2119 Monticello | **2024** | 2800140 Pearls (5D-1, 4 PURs, 3.0 ac) **+** 2800810 Vinedresser (5D-2, 9 PURs, 4.0 ac) | 3.0 + 4.0 = **7.0 ac** vs 2.718 GIS | Apr 2024 (Pearls) -> Jun–Jul 2024 (Vinedresser) | Operator handoff mid-season; Vinedresser inflated planted acres from 3.0 to 4.0 ac (+47% over GIS). |
| 049-010-037 2119 Monticello | **2026** | 2801013 Bazan (5D-2 Valleydoon II, 14 PURs, 3.0 ac) **+** 2800201 Heritage (5D-2 La Amistad, 9 PURs, 4.5 ac planted / 4.0 ac treated) | 3.0 + 4.5 = **7.5 ac** vs 2.718 GIS | Mar 25–Jun 4 (Bazan) -> Jun 10 (Heritage) | Both active in June 2026 (6 days apart!) on the exact same 2.718 GIS acre parcel; Heritage inflated planted acres to 4.5 ac (+65.6% over GIS). |

---

## 7. EXACT-AT-MAX BACK-CALCULATION SIGNATURE (FLAG c)

Across the 1,264 network PURs, **91 PURs** report an applied rate within ±0.5% of the exact EPA label maximum:
- **Pearls Farm Labor (2800140):** **26 PURs** (Pristine 7, GF-120 4, Lifeline 3, Alion 3, Vivando 3, Quintec 3, Cevya 1, Inspire Super 1, Nordox 1) — including **5 out of 5** 2025 Circle R fungicide sprays hitting 23.000, 5.000, 6.600, 20.000, and 1.250 to three decimal places.
- **Bianco Winegrowing (2800475):** **16 PURs** (Fusilade DX 8, GoalTender 2, Alion 2, Cevya 2, Prolivo 2, Quintec 1, Torino 1).
- **Heritage Vineyard Management (2800201):** **15 PURs** (Cevya 5, Prolivo 5, Nordox 3, Inspire Super 2).
- **Michael Wolf (2800981):** **7 PURs** (Inspire Super 7).

---

## 8. RECOMMENDED AGENCY ACTIONS (HOLD FOR CYRUS APPROVAL)
1. **Napa County Agricultural Commissioner & CA DPR Enforcement Branch:** Submit formal FAC § 12973 (use in conflict with labeling) & FAC § 12992 / 3 CCR § 6627 (false/inaccurate PUR reporting) enforcement referral citing the **49 Grade-A reported-acre over-label PURs** (leading with Bianco's Jan 22, 2025 4-herbicide 1.11 ac vs 4.25 ac tank-mix, Vinedos AP/Heritage's June 10–11, 2026 double Torino 6.00 oz/ac passes, Pearls' 4x 444 oz/ac GF-120 NF sprays, Bianco's 6.41 oz/ac Cevya spray, and Flores/Vinedresser/Pearls/Bazan 6.00–6.80 oz/ac Torino sprays).
2. **Targeted CPRA to Napa County Ag Commissioner:** Request the **Site Maps / Block Polygons** for 2800140 / 7E-2 (Pearls Circle R), 2800475 / 7E-1 (Bianco Circle R), 2800650 / 7E-2 (Vinedos AP La Fe), and 2800201 / 7E-1, 7E-3, 5D-2 (Heritage) plus all **PCA Pest Control Recommendations** (3 CCR § 6556) for the flagged Document #s.
