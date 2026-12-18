
import glob, os
os.chdir('/workspace/gro115_v3/filings')
f = glob.glob('09_*.md')[0]
t = open(f).read()
t = t.replace("Six Targeted Agency Requests", "Eight Targeted Agency Requests", 1)
t = t.rstrip() + """

---

## CPRA G (ADDED DECEMBER 18, 2026) — Napa County PBES Environmental Health / Water Resources — Well Permits and MST Groundwater Files
**Submit via:** https://countyofnapa.nextrequest.com/ (PBES)
**Subject:** California Public Records Act Request — Well Permits, MST Groundwater Permits, Meter Logs and Extraction Caps (E24-00062, E21-00645, 90-00093, E22-00379, E20-00509, E23-00074, E24-00400)

To Napa County PBES:

Under Gov. Code § 7920.000 et seq., I request electronic copies of:
1. The complete permit files, hydrogeologic reviews, extraction caps, and annual meter logs for **E24-00062** and **E21-00645** (APN 049-242-001, 3162 Vichy Ave; 937-ft, 300 GPM irrigation well WCR2024-005764, completed June 21, 2024).
2. The complete file and all compliance correspondence for legacy MST groundwater permit **90-00093** (APN 049-010-037).
3. The permit files for **E22-00379** (APN 032-550-024, 200 GPM Domestic well), **E20-00509** (APN 032-550-022, 70 GPM Domestic well), **E23-00074** (APN 034-190-018, 200 GPM Domestic well), and **E24-00400** (APN 027-450-027, monitoring wells).
4. All P06-01508 Condition 6 semi-annual hydrogeologist reports and pre-phase hydrogeologist reviews submitted since July 2021, and any notice of the next report due January 31, 2027.

Cyrus G. Massoumi | cc@llmasos.com

---

## CPRA H (ADDED DECEMBER 18, 2026) — SWRCB Division of Water Rights — Circle S Reservoir License Reports and Domestic/Livestock Registrations
**Submit via:** CalEPA Complaint / Records Portal or dwr@waterboards.ca.gov
**Subject:** California Public Records Act Request — Reports of Licensee for A022999 and A024836 (Circle S Reservoir), and Use Records for D030481 and L032118

To the State Water Resources Control Board, Division of Water Rights:

Under Gov. Code § 7920.000 et seq., I request electronic copies of:
1. All Reports of Licensee filed for **A022999** (48 AF) and **A024836** (83 AF), Circle S Reservoir, Circle R Ranch, LLC, for 2015 through 2025, including the **2022 reports filed Dec. 2, 2022**, and any amended reports, petitions, complaints, inspections, or enforcement records on those licenses.
2. Inspection and use-verification records for **D030481** (APN 034-190-018, Small Domestic Use Registration on a 12.183-acre vineyard) and **L032118** (APN 032-550-022, Livestock Registration).
3. DSOD records for Circle S Dam (DSOD 2417.0): current hazard classification, inspection reports since 2019, inundation map approval status, and owner of record.

Cyrus G. Massoumi | cc@llmasos.com
"""
open(f, 'w').write(t)
print('ok', f)

# 01B: add well + condition 6 calendar note
f = glob.glob('01B_*.md')[0]
t = open(f).read()
anchor = "## PART II — TIER 2 FIELD-VERIFICATION LEADS"
assert anchor in t
add = """### Added December 18, 2026 — Deep Irrigation Well on 3162 Vichy Ave (APN 049-242-001) and Condition 6 Reporting Calendar
- **APN 049-242-001 (3162 Vichy Ave, Esteban Llamas):** County permit **E24-00062** (issued April 10, 2024) allowed a **937-foot, 300 GPM** well classed "Water Supply Irrigation - Landscape", completed June 21, 2024 (**WCR2024-005764**). The parcel is in MST Groundwater-Deficient Area Unit 3 (NCC Ch. 13.15), still has 3.373 acres of vines outside replant ECP P21-00241, and had prior MST groundwater permit E21-00645. Please pull the E24-00062 and E21-00645 files, meter logs and extraction caps.
- **P06-01508 Condition 6:** **10 straight semi-annual hydrogeologist reporting cycles** (July–Dec 2021 through Jan–June 2026) have passed with no report on file in Accela. The next report (July–Dec 2026) is due **January 31, 2027**. Please hold the Condition 6 hearing requested above.
- **MST groundwater permits:** APN 049-250-009, APN 061-140-016 (2112 Monticello Rd) and APN 046-351-011 (2110 Penny Ln) show zero NCC Ch. 13.15 groundwater permits in PBES records.

---

"""
t = t.replace(anchor, add + anchor, 1)
open(f, 'w').write(t)
print('ok', f)
