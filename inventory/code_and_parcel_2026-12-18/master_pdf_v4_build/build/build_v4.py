import re, os, glob, markdown
from pypdf import PdfReader, PdfWriter
from weasyprint import HTML
import fixes
fixes.FAMILY_RULES = [r for r in fixes.FAMILY_RULES if '3149' not in r[0]]

SRC = "/workspace/pedroza_canonical_code_inventory"
W = "/workspace/v4_pbes/build"
os.chdir(W)
csstxt = open(f"{W}/css.txt").read()
css = csstxt[csstxt.index('css = """')+9 : csstxt.index('"""', csstxt.index('css = """')+9)]
css += """
.small { font-size: 8.6pt; }
"""

def md2html(text, drop_h1=True):
    t = fixes.fixsep(fixes.fixlists(text))
    h = markdown.markdown(t, extensions=["tables", "sane_lists"])
    if drop_h1:
        h = re.sub(r"<h1>.*?</h1>", "", h, count=1, flags=re.S)
    for a, b in [(4, 5), (3, 4), (2, 3)]:
        h = h.replace(f"<h{a}>", f"<h{b}>").replace(f"</h{a}>", f"</h{b}>").replace(f"<h{a} ", f"<h{b} ")
    return h

def prep(fn, name=None):
    t = fixes.fixes_v3(fixes.base_clean(open(f"{SRC}/{fn}").read()))
    if name: t = fixes.drop_lines(t, name)
    if name == "E7": t = fixes.e7_trim(t)
    return fixes.family(t)

# ---------- front ----------
front = "".join(open(f"{W}/front{i}.html").read() for i in (1, 2, 3))
front = fixes.family(fixes.fixes_v3(front))
front = front.replace("Complete End-to-End Report</h1>", "Complete End-to-End Report<br>v4</h1>")
front = front.replace('<p><a href="#p1">Part 1 — Executive Master Index (new findings first)</a></p>',
  '<p><a href="#p1">Part 1 — Executive Master Index (new findings first)</a></p>\n<p class="sub"><a href="#p1v4">1.0v4 Expanded v4: 7 Hits, Dollar Exposure &amp; Net-New Criminal/FPPC</a> · <a href="#p1v3">1.0 New in v3 (Wave-3: E9–E11 and cross-audit reconciliations)</a> · <a href="#p1new">1.0v2 New in v2: E5–E8 sweeps</a> · <a href="#p1v">1.1 The verdict</a></p>')
front = front.replace('<a href="#p1v">1.1 The verdict</a> · <a href="#p1sol">', '<a href="#p1sol">')
front = re.sub(r'<p class="sub"><a href="#e1">3\.4.*?</p>', lambda m: m.group(0), front)
front = front.replace('<p><a href="#p4">Part 4 — Visual Evidence: 11 Aerial Timelines, 1993–2025</a></p>',
  '<p class="sub"><a href="#e5">3.8 New parcels audit (E5)</a></p>\n<p class="sub"><a href="#e6">3.9 Wineries, ABC licenses, labor contractors and pesticide reports (E6)</a></p>\n<p class="sub"><a href="#e7">3.10 Clover Flat quitclaim deeds and the County staff trail (E7)</a></p>\n<p class="sub"><a href="#e8">3.11 Pacific Hospitality Group, Pedroza, Dodd and Soscol Junction (E8)</a></p>\n<p class="sub"><a href="#e9">3.12 Dams, reservoirs, wells and water rights (E9, Wave-3)</a></p>\n<p class="sub"><a href="#e11">3.13 PPP loans, liens, courts and back-tax model (E11, Wave-3)</a></p>\n<p class="sub"><a href="#e10">3.14 Regional boards, donors and airport votes (E10, Wave-3)</a></p>\n<p><a href="#p4">Part 4 — Visual Evidence: 15 Aerial Timelines, 1993–2025</a></p>')
front = front.replace('<h2 id="p1v">1.1 The verdict</h2>', open(f"{W}/new_front_v4.html").read() + "\n" + open(f"{W}/new_front_v3.html").read() + '\n' + open(f"{W}/new_front.html").read().replace('<h2 id="p1new">1.0 New in this v2 edition', '<h2 id="p1new">1.0v2 New in this v2 edition') + '\n<h2 id="p1v">1.1 The verdict</h2>')
front = front.replace("December 18, 2026 · Prepared for Cyrus G. Massoumi", "December 18, 2026 · v4 · Prepared for Cyrus G. Massoumi")

dossier = md2html(fixes.family(fixes.fix_oldsonoma_body(prep("total_complaints_v2_2026-12-18/00_MASTER_END_TO_END_DOSSIER_2026-12-18.md"))))

sweeps = [
 ("e4", "3.1 Courts, Federal Alcohol Labels (TTB), OSHA, Labor and Waste Enforcement", "E4_ENFORCEMENT_COURTS_TTB_REPORT_2026-12-18.md", None),
 ("e2", "3.2 Companies, Officers and 21 New Parcels", "E2_CORPORATE_SHELL_PARCEL_REPORT_2026-12-18.md", None),
 ("e3", "3.3 County Money, Contracts, Airport Leases and Tourism", "E3_MONEY_CONTRACTS_AIRPORT_REPORT_2026-12-18.md", "E3"),
 ("e1", "3.4 Post-Office Lobbying and Pacific Hospitality Group", "E1_LOBBYING_PHG_REPORT_2026-12-18.md", None),
 ("x1", "3.5 Pesticide Rate Math", "X1_PUR_RATE_MATH_REPORT_2026-12-18.md", None),
 ("x3", "3.6 Water Board Enrollment, Stream Setbacks and Aerial Planting Dates", "X3_X4_X5_WATER_SETBACK_AERIAL_REPORT_2026-12-18.md", None),
 ("s7", "3.7 Michael Murray, Political Law and the Deadline Calendar", "S7_X7_MURRAY_POLITICAL_SOL_REPORT_2026-12-18.md", None),
 ("e5", "3.8 New Parcels Audit: 24 Parcels, Slope, Setbacks, Erosion Plans and Murray Form 700s", "E5_NEW_PARCELS_AUDIT_REPORT_2026-12-18.md", None),
 ("e6", "3.9 Wineries, ABC Licenses, Labor Contractors, Pesticide Reports and Permit Gaps", "E6_WINERY_FLC_PUR_ACCELA_REPORT_2026-12-18.md", "E6"),
 ("e7", "3.10 Clover Flat Quitclaim Deeds and the County Staff Waiver and Enforcement Trail", "E7_SEC1090_QUITCLAIM_STAFF_REPORT_2026-12-18.md", "E7"),
 ("e8", "3.11 Pacific Hospitality Group, Pedroza, Dodd and Soscol Junction", "E8_PHG_PEDROZA_DODD_SOSCOL_REPORT_2026-12-18.md", None),
 ("e9", "3.12 Dams, Reservoirs, Wells and Water Rights Across 65 Network Parcels (Wave-3)", "E9_DAMS_RESERVOIRS_WATER_REPORT_2026-12-18.md", None),
 ("e11", "3.13 PPP Loans, Liens, Courts, Labor Enforcement and the 4-Year Back-Tax Model (Wave-3)", "E11_PPP_LIENS_COURTS_DEEP_REPORT_2026-12-18.md", None),
 ("e10", "3.14 Regional Boards, Donor and Lobbyist-Client Cross-Join, Airport FBO Votes (Wave-3)", "E10_REGIONAL_BOARDS_DONORS_REPORT_2026-12-18.md", None),
]
deep = ""
for sid, title, fn, nm in sweeps:
    deep += f'<h2 id="{sid}" class="newpage">{title}</h2>\n' + md2html(prep(fn, nm)) + "\n"

de = open(f"{SRC}/DEEP_ENTITY_AND_REGULATORY_VIOLATIONS_2026-12-18.md").read()
mm = re.search(r"### 2\. Full 252,204-Row.*?(?=\n### 3\.)", de, flags=re.S)
late = markdown.markdown(fixes.fixlists(fixes.family(fixes.fixes4(fixes.base_clean(mm.group(0))))), extensions=["tables"])
late = late.replace("<h3>", "<h4>").replace("</h3>", "</h4>")
deep = deep.replace('<h2 id="x3"', '<h3>Late pesticide reports and over-reported acres (full count)</h3>' + late + '\n<h2 id="x3"', 1)

mori_note = """
<h3>4300 Atlas Peak (032-120-032): corrected pond size and two net-new hits</h3>
<ul>
<li><b>Pond:</b> 0.31 ac (County Water_Bodies polygon 166586, wholly on the parcel), 440 ft from the nearest mapped stream. The earlier figure came from the federal NHD layer and is replaced.</li>
<li><b>Closer stream:</b> T&amp;M's registered field 7E-2 (Op-ID 2800501, 2026) comes within <b>36.9 ft</b> of an unnamed tributary (County stream 2571) at 38.43544, -122.24019, outside any erosion control plan. That is inside even the 55-ft minimum setback, and closer than the 54 ft vine-layer distance to the mapped stream.</li>
<li><b>Land Trust overlap:</b> approved replant Block 3 (P25-00313) encroaches <b>0.091 ac (3,953 sq ft)</b> onto neighboring Land Trust of Napa County parcel <b>032-480-028</b>. T&amp;M's registered field covers 0.110 ac of 032-480-028.</li>
<li>P25-00313: County ECP layer shows approval on Jan 8, 2026; Accela still shows it Ready to Issue, not issued. Either way, the February 2026 planting ran ahead of an issued permit.</li>
</ul>
"""
deep = deep.replace('<h2 id="e5"', mori_note + '\n<h2 id="e5"', 1)

caps = [
 ("049-010-037_Pedroza_037_2119Monticello", "2119 Monticello Rd (049-010-037), Pedroza. Bare hillside in 1993; graded by 2002; 2.718 acres of vines after that, on an average 8.10% slope, with no erosion control plan."),
 ("049-250-009_Pedroza_009_3149Vichy", "APN 049-250-009, Pedroza / Vinedos AP. No vines from 2002 through 2021: the 2018 and 2021 photos show mowed grass and small garden beds, and the Dec 12, 2024 aerial (Exhibit A) shows the same bare grass; vineyard rows first appear in the 2025 photo, after the Pedrozas bought on Dec 19, 2024, so the whole vineyard is post-purchase; +5,003 sq ft not on the tax roll."),
 ("032-550-013_Read_013_21.93ac_out_ECP", "Circle R Ranch (032-550-013), Read. Central and south blocks were bare pasture through 2011; vineyard rows appear between 2011 and 2018. 21.926 acres sit outside the approved erosion control plan."),
 ("032-550-022_Read_022_7.20ac_and_Pond", "Circle R Ranch (032-550-022), Read. All 7.203 acres of vines planted 2011–2018, outside the erosion control plan; on-stream pond (Grade B). Site of the Pearls (Op-ID 2800140, Site ID 7E-2) 4.12-times fungicide question."),
 ("032-550-015_Read_015_Pond_0.148ac", "Circle R Ranch (032-550-015), Read. Pond area checked across 1993–2025; no dam seen, so this pond was dropped as a finding."),
 ("032-120-032_Mori_032_4300AtlasPeak_and_Pond", "4300 Atlas Peak Rd (032-120-032), Mori. Cleared in July 2025 before replant permit P25-00313 was filed; vines 54 ft from a mapped stream where 65 ft is required; T&M field 7E-2 (Op-ID 2800501) within 36.9 ft of unnamed tributary (County stream 2571); 0.31-acre pond (County Water_Bodies polygon 166586) 440 ft off-stream."),
 ("032-120-027_Mori_027_4310AtlasPeak", "4310 Atlas Peak Rd (032-120-027), Mori / White Rabbit. Vineyard already planted in 1993 (grandfathered for county erosion rules), but never joined the Region 5 water program."),
 ("032-160-084_Vinedos_084_LaFe", "La Fe vineyard (032-160-084), Vinedos AP. New phase cleared in 2021 and planted after; site of the June 10–11, 2026 Heritage Torino sprays."),
 ("032-160-089_Vinedos_089_4110AtlasPeak", "4110 Atlas Peak Rd / Las Damas (032-160-089), Vinedos AP. Planted 1993–2002; 0.732 acres outside the erosion control plan; Region 5 water program non-member. Land case."),
 ("046-351-011_Flores_011_2110PennyLn", "2110 Penny Ln (046-351-011), Flores / Thriving Vineyards. Unplanted 1993–2005; planted 2005–2011; 0.6587 acres of vines inside the 55-ft Kreuse Creek setback."),
 ("047-280-022_Flores_022_1190BayviewAve", "1190 Bayview Ave (047-280-022), Flores / Thriving Vineyards. Planted 1993–2002; new southeast barn built 2018–2021; 4.501 of 7.675 vine acres outside any erosion control plan (Grade B)."),
]
caps5 = [
 ("e5/061-140-016_Mori_SilverTrail_2112Monticello", "2112 Monticello Rd (061-140-016), Brandt Mori / Silver Trail Ventures LLC. Bare pasture in 1993 and 2002; vineyard by 2005; ripped and graded to bare soil again in 2021. 3.888 acres of vines with no erosion control plan; vines 19.5 ft from Milliken Creek where 45 ft is required."),
 ("e5/049-242-001_Llamas_3162Vichy", "3162 Vichy Ave (049-242-001), Esteban Llamas. Central, south and east flats were bare pasture and a pond in 1993; vineyard expanded 1993–2018; pond drained and graded by 2021–2025. 3.373 of 5.989 vine acres sit outside replant ECP P21-00241."),
 ("e5/034-190-018_Lamoreaux_2200WOakKnoll", "2200 W Oak Knoll Ave (034-190-018), Lamoreaux. East-bank vineyard predates 1993; a new west-bank block was bare pasture in 2005 and full vineyard rows by 2011–2018. 12.183 vine acres with no erosion control plan; vines 34.7 ft from Dry Creek where 55 ft is required."),
 ("e5/027-450-033_Pestoni_1673StHelenaHwy", "1673 St. Helena Hwy (027-450-033), Pestoni Brothers. Flat valley floor; vineyard 20.7 ft from a Bale Slough tributary where 45 ft is required, but 1993 aerials show it already planted (grandfathered unless replanted later). Grade B."),
]
aer = '<h1 id="p4" class="newpage">Part 4 — Visual Evidence: 15 Aerial Timelines, 1993–2025</h1><p>Each strip shows the same parcel in Napa County aerial photos from 1993, 2002, 2005, 2011, 2014, 2018, 2021 and 2025 (some years have no photo on file and show black). They show when vines, grading and buildings first appeared. Aerials 1–11 are the original set; aerials 12–15 are the new set from the new-parcels audit.</p>'
for i, (f, c) in enumerate(caps + caps5, 1):
    aer += f'<div class="aerial"><img src="aerials/{f}.jpg"><p class="cap"><b>Aerial {i}.</b> {c}</p></div>'



e9_add = """
<h3 id="e9muse">Circle S Reservoir water licenses and dam records: cross-audit notes</h3>
<ul>
<li><b>Muse Wave 3 water lead (Lead / Grade B):</b> Muse reports that in its 2022 Reports of Licensee, filed Dec. 2, 2022, under both Circle S Reservoir licenses (<b>A022999</b>, 48 AF/yr, and <b>A024836</b>, 83 AF/yr), Circle R Ranch answered <b>"not in compliance"</b> and stated that a storm event resulted in collection to storage <b>outside the allowed Nov. 1 – May 15 diversion season</b> (the 48 AF license reporting its full 48 AF collected to storage that year). Muse reports that neither license has a storm exception, that no amended report or SWRCB authorization exists, and that SWRCB shows zero enforcement cases, protests or petitions (Water Code § 1052). The licensee reports are not held on disk here and were not re-pulled for v3, so this stays a Lead until the two reports are attached.</li>
<li><b>Dam records checked against the federal NID download updated Dec. 17, 2026:</b> Circle S (NID CA01141 / DSOD 2417.0) is listed as <b>High</b> hazard potential, last inspected <b>Feb. 12, 2025</b>, inundation map added to NID = <b>Yes</b>, owner <b>Circle R Ranch LLC</b>. The cross-audit notes (Significant vs. High hazard, last published inspection Dec. 18, 2019, no approved breach inundation map, owner of record still a pre-2015 ranch company) do not match that download and are <b>not adopted</b>; the DSOD state record would settle any difference.</li>
<li><b>Foss Valley Dam (DSOD 2415.0):</b> owner of record in the dam inventory is <b>Atlas Peak Vineyards</b>, the original name of the Antinori family's Napa estate at 3700 Soda Canyon Rd (completed 1988), on 032-550-004. It is joined to Antinori by name, address and history, not yet by deed or Assessor record. It is not owned by Read or Pedroza.</li>
</ul>
"""
deep = deep.replace('<h2 id="e11"', e9_add + '\n<h2 id="e11"', 1)

e11_add = """
<h3 id="e11rec">Back-tax figures reconciled: roll-based floor and full-value model</h3>
<ul>
<li><b>Strict roll-based floor (Muse Track D), 7 parcels:</b> $2,292,039.59 escaped assessed value, <b>$108,184.28</b> in 4-year basic levy plus statutory interest, with no § 504 penalty because failure to file is not yet proved from the roll alone. APN 049-250-009: $37,026.50. La Fe 032-160-084: $23,355.62.</li>
<li><b>Full-value E11 model, same 7 parcels:</b> <b>$186,931</b> mid with § 506 interest ($109,560 low / $268,041 high); <b>$226,535</b> mid with the 25% § 504 penalty ($324,830 high). Pedroza's 3 parcels alone: $118,877 ($144,063 with penalty).</li>
<li><b>2119 Monticello (049-010-037):</b> the row above covers the <b>+523 sq ft structure</b> only. Its vines are on the roll: the Assessor carries <b>$85,496</b> of vines.</li>
</ul>
<h3>1827 Clay St loan: reporting years</h3>
<p>On 2022-0020191 the borrowers were Alfredo and Brenda Pedroza personally, with the Flores Martinez Trust as co-buyer, and Flores Martinez personally was the lender. Napa Valle LLC was not a borrower. The loan was outstanding 53 days in 2022 only, so the loan non-disclosure count covers the <b>2022 Form 700 only</b> (criminal deadline April 4, 2027).</p>
<h3>190 Camino Oruga licensee count</h3>
<p>Record conflict kept open: 3 federal TTB permits vs. about 17 CA ABC licensees (17 entities, 20 license rows in the table above). The CA ABC premises record is the settling record.</p>
"""
deep = deep.replace('<h2 id="e10"', e11_add + '\n<h2 id="e10"', 1)

html = f"""<!doctype html><html><head><meta charset="utf-8"><title>Pedroza Network — Complete End-to-End Report v4, December 18, 2026</title><style>{css}</style></head><body>
{front}
<h1 id="p2" class="newpage">Part 2 — Full End-to-End Write-Up (earlier today)</h1>
{dossier}
<h1 id="p3" class="newpage">Part 3 — Sweep-by-Sweep Deep Dives</h1>
<p>The full reports from each sweep, with their tables and source records. Sections 3.8 to 3.11 are new in v2. Sections 3.12 to 3.14 are the Wave-3 sweeps, new in v3. Internal tracking labels have been removed; every finding is stated with its facts and records.</p>
{deep}
{aer}
<h1 id="p5" class="newpage">Part 5 — Appendix: All 10 Ready-to-File Agency Complaints (v4: 01A and 01B restored from the sent December 14, 2026 complaints)</h1>
<p>The next pages are the complete filings pack, corrected for v2, updated for v3, and rebuilt for v4 so that 01A and 01B carry every count from the December 14, 2026 complaints: 01A and 01B (County code office, PBES), 02 (Agricultural Commissioner / pesticide agency), 03 (water boards and City of Napa Utilities), 04 (FPPC), 05 (City of Napa code enforcement), 06 (ABC and TTB), 07 (state labor department and U.S. DOL), 08 (Assessor), and 09 (records requests). Family homes are cited by APN only. Nothing has been filed or sent.</p>
</body></html>"""

html = html.replace("(plus $1,937,418 in FY16–FY21 = <strong>$57,784,970.77</strong> total)", "(plus $1,937,418 in FY16–FY21 = <strong>$57,784,970.77</strong> grand total, an unreconciled Lead)")
html = html.replace("<strong>Grand Total VNV County Contracts</strong>", "<strong>Grand Total VNV County Contracts (unreconciled Lead)</strong>")

def wbr(h):
    def cell(m):
        s = m.group(0)
        # add break opportunities after _ - . / inside text nodes
        parts = re.split(r'(<[^>]+>)', s)
        out = []
        for p in parts:
            if p.startswith('<'):
                out.append(p)
            else:
                out.append(re.sub(r'([_\-./])(?=\S)', r'\1<wbr>', p))
        return ''.join(out)
    return re.sub(r'<t[dh][^>]*>.*?</t[dh]>', cell, h, flags=re.S)

VICHY_FIX = [
 ("only planting after the Pedrozas' Dec. 19, 2024 purchase (over 0.25 ac) is attributed to them.",
  "the whole vineyard was planted after the Pedrozas' Dec. 19, 2024 purchase. The 2018 and 2021 County photos and the Dec. 12, 2024 aerial (Exhibit A) show mowed grass and garden beds, not vines; vineyard rows first appear in the 2025 photo."),
 ("the Pedrozas bought on Dec 19, 2024, so only the post-purchase planting (over 0.25 ac) is theirs;",
  "the Pedrozas bought on Dec 19, 2024, and the whole vineyard was planted after that;"),
 ("The 2002–2014 aerials show no vines and no center-north building. Both appear in 2018–2021. More deer-fenced, drip-irrigated vines were planted after December 12, 2024.",
  "The aerials from 2002 through 2021 show no vines. The 2018 and 2021 County photos and the December 12, 2024 aerial (Exhibit A) show the east/front yard as mowed grass with small garden beds. Vineyard rows first appear in the 2025 photo, planted after the Pedrozas bought on December 19, 2024. A center-north building appears by 2018–2021."),
 ("new building built 2018–2021; vineyard rows appear 2018–2021;",
  "new building built 2018–2021; no vineyard rows in 2018, 2021 or on December 12, 2024 (mowed grass); vineyard rows first appear in the 2025 photo, after the December 19, 2024 purchase;"),
]
html = html.replace("APN correction on CE26-00291, Vichy case number,", "3149 Vichy Avenue case number, restated counts,")
html = html.replace("Correct CE26-00291 to 032-160-084; case number for Vichy;", "Open a case and give the case number for 3149 Vichy Avenue;")
print('ce2691 row fix', html.count('Correct CE26-00291'))
for a, b in VICHY_FIX:
    n = html.count(a)
    print('vichy fix', n, a[:50])
    html = html.replace(a, b)
html = wbr(html)
open(f"{W}/master_v4.html", "w").write(html)
HTML(f"{W}/master_v4.html", base_url=W).write_pdf(f"{W}/master_body_v4.pdf")
print("body pages", len(PdfReader(f"{W}/master_body_v4.pdf").pages))


# v3 deadline rows
front = front.replace('<tr><td><b>Mar 31, 2027</b></td><td>103</td>',
 '<tr class="urgent"><td><b>Jan 31, 2027</b></td><td>44</td><td>Next P06-01508 Condition 6 hydrogeologist report due (10 straight cycles missed since July 2021)</td><td>P06-01508 Condition 6 — County permit compliance</td></tr>\n<tr><td><b>Mar 31, 2027</b></td><td>103</td>', 1)
front = front.replace('<tr><td><b>May 5, 2027</b></td><td>138</td>',
 '<tr class="urgent"><td><b>Jun 28, 2027</b></td><td>192</td><td>Pedroza as MTC Chair: June 28, 2023 AYE vote allocating $20,000,000 RM3 cash to SR-29 Soscol Junction next to PHG Meritage, while PHG paid him $10,000+ (MTC Event 5740, File 23-0760, Res. 4583)</td><td>Gov. Code §§ 87100, 91011 — <b>4-year criminal deadline</b>; § 91000.5 FPPC to June 28, 2028; 18 U.S.C. § 666 to June 28, 2028; Penal Code §§ 68, 165 to June 28, 2029</td></tr>\n<tr><td><b>May 5, 2027</b></td><td>138</td>', 1)

# ---------- filings ----------
fcss = css.replace("font-size: 9.6pt", "font-size: 9.3pt")
os.makedirs(f"{W}/filings_pdf", exist_ok=True)
for f in sorted(glob.glob(f"{W}/filings/*.md")):
    n = os.path.basename(f)[:-3]
    t = open(f).read()
    h = markdown.markdown(fixes.fixsep(fixes.fixlists(t)), extensions=["tables", "sane_lists"])
    doc = f'<!doctype html><html><head><meta charset="utf-8"><style>{fcss} h1{{bookmark-level:none}} h2{{bookmark-level:none}} h3{{bookmark-level:none}}</style></head><body>{h}</body></html>'
    HTML(string=doc, base_url=W).write_pdf(f"{W}/filings_pdf/{n}.pdf")
    print(n, len(PdfReader(f"{W}/filings_pdf/{n}.pdf").pages))
