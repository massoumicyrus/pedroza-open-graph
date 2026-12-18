import re, os, glob, markdown
from pypdf import PdfReader, PdfWriter
from weasyprint import HTML
import fixes

SRC = "/workspace/pedroza_canonical_code_inventory"
W = "/workspace/gro111_v2"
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
    t = fixes.fixes4(fixes.base_clean(open(f"{SRC}/{fn}").read()))
    if name: t = fixes.drop_lines(t, name)
    if name == "E7": t = fixes.e7_trim(t)
    return fixes.family(t)

# ---------- front ----------
front = "".join(open(f"{W}/front{i}.html").read() for i in (1, 2, 3))
front = fixes.family(fixes.fixes4(front))
front = front.replace("Complete End-to-End Report</h1>", "Complete End-to-End Report<br>v2</h1>")
front = front.replace('<p><a href="#p1">Part 1 — Executive Master Index (new findings first)</a></p>',
  '<p><a href="#p1">Part 1 — Executive Master Index (new findings first)</a></p>\n<p class="sub"><a href="#p1new">1.0 New in v2: E5–E8 sweeps, new aerials and audit fixes</a> · <a href="#p1v">1.1 The verdict</a></p>')
front = front.replace('<a href="#p1v">1.1 The verdict</a> · <a href="#p1sol">', '<a href="#p1sol">')
front = re.sub(r'<p class="sub"><a href="#e1">3\.4.*?</p>', lambda m: m.group(0), front)
front = front.replace('<p><a href="#p4">Part 4 — Visual Evidence: 11 Aerial Timelines, 1993–2025</a></p>',
  '<p class="sub"><a href="#e5">3.8 New parcels audit (E5)</a></p>\n<p class="sub"><a href="#e6">3.9 Wineries, ABC licenses, labor contractors and pesticide reports (E6)</a></p>\n<p class="sub"><a href="#e7">3.10 Clover Flat quitclaim deeds and the County staff trail (E7)</a></p>\n<p class="sub"><a href="#e8">3.11 Pacific Hospitality Group, Pedroza, Dodd and Soscol Junction (E8)</a></p>\n<p><a href="#p4">Part 4 — Visual Evidence: 15 Aerial Timelines, 1993–2025</a></p>')
front = front.replace('<h2 id="p1v">1.1 The verdict</h2>', open(f"{W}/new_front.html").read() + '\n<h2 id="p1v">1.1 The verdict</h2>')
front = front.replace("December 18, 2026 · Prepared for Cyrus G. Massoumi", "December 18, 2026 · v2 · Prepared for Cyrus G. Massoumi")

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
 ("049-250-009_Pedroza_009_3149Vichy", "APN 049-250-009, Pedroza / Vinedos AP. No vines and no center-north building from 2002 to 2014; both appear by 2018–2021, before the Pedrozas bought on Dec 19, 2024; only the planting after that purchase (over 0.25 ac) is attributed to the Pedrozas; +5,003 sq ft not on the tax roll."),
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

html = f"""<!doctype html><html><head><meta charset="utf-8"><title>Pedroza Network — Complete End-to-End Report v2, December 18, 2026</title><style>{css}</style></head><body>
{front}
<h1 id="p2" class="newpage">Part 2 — Full End-to-End Write-Up (earlier today)</h1>
{dossier}
<h1 id="p3" class="newpage">Part 3 — Sweep-by-Sweep Deep Dives</h1>
<p>The full reports from each sweep, with their tables and source records. Sections 3.8 to 3.11 are new in v2. Internal tracking labels have been removed; every finding is stated with its facts and records.</p>
{deep}
{aer}
<h1 id="p5" class="newpage">Part 5 — Appendix: All 10 Ready-to-File Agency Complaints (v2, corrected)</h1>
<p>The next pages are the complete filings pack, corrected for v2: 01A and 01B (County code office, PBES), 02 (Agricultural Commissioner / pesticide agency), 03 (water boards and City of Napa Utilities), 04 (FPPC), 05 (City of Napa code enforcement), 06 (ABC and TTB), 07 (state labor department and U.S. DOL), 08 (Assessor), and 09 (records requests). Family homes are cited by APN only. Nothing has been filed or sent.</p>
</body></html>"""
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
html = wbr(html)
open(f"{W}/master_v2.html", "w").write(html)
HTML(f"{W}/master_v2.html", base_url=W).write_pdf(f"{W}/master_body_v2.pdf")
print("body pages", len(PdfReader(f"{W}/master_body_v2.pdf").pages))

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
