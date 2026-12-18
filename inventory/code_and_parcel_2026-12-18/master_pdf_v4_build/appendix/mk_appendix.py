import re, os, html, glob
from weasyprint import HTML
from pypdf import PdfReader, PdfWriter

A = "/workspace/v4_pbes/audit"
S = A + "/sent_msgs"
OUT = "/workspace/v4_pbes/appendix"

def clean(t):
    t = t.replace('\u2011', '-').replace('\f', '\n')
    # redact Cyrus phone
    t = re.sub(r'\(?415\)?[-. ]*548[-. ]*0666', '[phone redacted]', t)
    # drop tracking / urldefense wrappers
    t = re.sub(r'<https://urldefense[^>]*>', '', t)
    t = re.sub(r'<mailto:[^>]*>', '', t)
    return t

def email_body(mid):
    t = open(f"{S}/{mid}.txt").read()
    lines = t.split('\n')
    hdr = lines[0]
    meta = {}
    for ln in lines[:6]:
        if ln.startswith('SUBJECT:'): meta['subj'] = ln[8:].strip()
        if ln.startswith('ATT:'): meta['att'] = ln[4:].strip()
    m = re.search(r'\| (\S+) \| FROM', hdr)
    meta['date'] = m.group(1) if m else ''
    to = re.search(r'\| TO (.*?) \| CC', hdr)
    meta['to'] = to.group(1).strip() if to else ''
    i = next((k for k, ln in enumerate(lines) if ln.startswith('TRUNC:')), 3)
    body = '\n'.join(lines[i+1:])
    body = re.split(r'\n#{10,} THREAD', body)[0]
    return meta, body

def unhardwrap(body):
    # join hard-wrapped lines inside paragraphs
    paras = re.split(r'\n\s*\n', body.strip())
    out = []
    for p in paras:
        ls = [l.rstrip() for l in p.split('\n')]
        if len(ls) > 1 and all(len(l) < 82 for l in ls):
            buf = []
            cur = ''
            for l in ls:
                s = l.strip()
                newitem = bool(re.match(r'^(-|\*|\d+[.)]|\(\w\)|[A-Z][A-Z /]+:?$)', s)) or (cur and cur.endswith(':'))
                if newitem and cur:
                    buf.append(cur); cur = s
                else:
                    cur = (cur + ' ' + s).strip()
            if cur: buf.append(cur)
            out.append('\n'.join(buf))
        else:
            out.append('\n'.join(l.strip() for l in ls))
    return '\n\n'.join(out)

def pdftext(path):
    import subprocess
    return subprocess.run(['pdftotext', '-layout', path, '-'], capture_output=True, text=True).stdout

def strip_pagenums(t):
    t = re.sub(r'^\s*.* - (page|p\.) \d+\s*$', '', t, flags=re.M)
    return t

CSS = """
@page { size: letter; margin: 0.7in 0.7in 0.7in 0.7in; @bottom-center { content: counter(page); font-size: 8pt; } }
body { font-family: 'DejaVu Sans', sans-serif; font-size: 8.8pt; line-height: 1.3; }
h1 { font-size: 15pt; } h2 { font-size: 12.5pt; page-break-before: always; border-bottom: 1px solid #444; }
.meta { font-size: 8.4pt; color: #222; margin-bottom: 6pt; }
pre { font-family: 'DejaVu Sans Mono', monospace; font-size: 7.2pt; white-space: pre-wrap; word-wrap: break-word; }
.email { white-space: pre-wrap; }
img { max-width: 100%; }
.note { font-size: 8.5pt; }
"""

sections = []  # (id, title, html)

def add_text_doc(sid, title, text, pre=True):
    t = clean(strip_pagenums(text))
    body = f'<pre>{html.escape(t)}</pre>' if pre else f'<div class="email">{html.escape(t)}</div>'
    sections.append((sid, title, f'<h2 id="{sid}">{html.escape(title)}</h2>\n{body}'))

def add_email(sid, title, mids):
    parts = [f'<h2 id="{sid}">{html.escape(title)}</h2>']
    for mid in mids:
        meta, body = email_body(mid)
        parts.append(f'<div class="meta"><b>Gmail message {mid}</b> · sent {html.escape(meta.get("date",""))} (UTC) · to {html.escape(meta.get("to",""))}<br><b>Subject:</b> {html.escape(meta.get("subj",""))}<br><b>Attachments:</b> {html.escape(meta.get("att","") or "none")}</div>')
        parts.append(f'<div class="email">{html.escape(clean(unhardwrap(body)))}</div><hr>')
    sections.append((sid, title, '\n'.join(parts)))

intro = """<h1 id="p6">Part 6 — Original Complaints and Sent Emails, as Filed or Sent</h1>
<p class="note">These are the complaints Cyrus G. Massoumi filed with the FPPC and sent to county and state agencies, reproduced as filed or sent. They are here so that every count, fact, exhibit, parcel, statute, dollar figure, date and request in them is part of this one report. The complainant's phone number is redacted. Nothing here has been sent.</p>
<ul>
<li>6.1 Sworn FPPC complaint COM-12122026-05630 (filed December 12, 2026), with its unsworn addendum summary</li>
<li>6.2 FPPC sworn complaint, Pedroza #1, Atlas Peak / Walt Ranch (filed December 14, 2026)</li>
<li>6.3 FPPC second sworn complaint, Pedroza #2, remaining counts (filed December 14, 2026)</li>
<li>6.4 FPPC sworn complaint, Michael Murray and others (filed December 14, 2026)</li>
<li>6.5 Sent email to PBES, 3149 Vichy Avenue complaint (December 14, 2026, 12:58 AM PT), and Exhibit A</li>
<li>6.6 Sent Napa County code compliance complaint, Atlas Peak (December 14, 2026), with the cover emails</li>
<li>6.7 Sent CDFW complaints: 3149 Vichy Avenue, and oak woodland and pond (December 14, 2026)</li>
<li>6.8 Sent CalEPA complaint, 3149 Vichy Avenue (December 14, 2026)</li>
<li>6.9 Sent State Water Board complaint, pond on APN 032-120-032 (December 14, 2026)</li>
<li>6.10 Sent Assessor letters: 3149 Vichy Avenue, and vines on APN 032-160-084 at $0</li>
<li>6.11 Sent email to Teresa Bledsoe, parcel breakdown (December 15, 2026)</li>
<li>6.12 Sent emails to Thomas Zeleny and the FPPC advice inbox, December 12, 2026: 47 conflict-of-interest items and 72 Form 700 items; nine officials</li>
<li>6.13 Sent records request to the Agricultural Commissioner, 3149 Vichy Avenue (December 14, 2026)</li>
<li>6.14 Prepared 3149 Vichy Avenue multi-agency complaint package (December 12, 2026), including the Agricultural Commissioner, U.S. EPA Region 9 and CSLB / Labor Commissioner complaints</li>
<li>6.15 Facts restored from earlier master reports and the canonical inventory</li>
<li>6.16 Napa County Public Records Act Request 26-2133 (December 12, 2026), with its 91 listed matters</li>
<li>6.17 All-Code and All-Real-Estate Sweep Restorations (4 APNs, 7 Deeds, 1 Well Permit, P06-01508 EIR 21 APNs)</li>
</ul>"""

add_text_doc('s61', '6.1 Sworn FPPC Complaint COM-12122026-05630 (filed December 12, 2026) — record copy', open(f'{A}/fppc_dec12.md').read(), pre=False)
add_text_doc('s62', '6.2 FPPC Sworn Complaint, Pedroza #1 — Atlas Peak / Walt Ranch (filed December 14, 2026)', pdftext('/workspace/pedroza_atlas_fppc/out/Pedroza_FPPC_Sworn_Complaint_Atlas_Peak_v1.pdf'))
add_text_doc('s63', '6.3 FPPC Second Sworn Complaint, Pedroza #2 — remaining counts (filed December 14, 2026)', pdftext(f'{A}/fppc_second_drive.pdf'))
add_text_doc('s64', '6.4 FPPC Sworn Complaint — Michael A. Murray, Alfredo Pedroza, Local People for Balanced Leadership, Friends of Alfredo Pedroza for Supervisor 2024, Pearls Farm Labor, Inc. (filed December 14, 2026)', pdftext(f'{A}/fppc_murray_dec14.pdf'))
add_email('s65', '6.5 Sent email to PBES — 3149 Vichy Avenue (APN 049-250-009) complaint, December 14, 2026, 12:58 AM PT', ['1a273c65e91d520f'])
sections[-1] = (sections[-1][0], sections[-1][1], sections[-1][2] + '<p><b>Exhibit A, attached to that email: December 12, 2024 aerial showing the east/front yard as bare mowed grass.</b></p><img src="Exhibit_A_Dec12_2024_Aerial_Bare_Grass.png">')
add_email('s66', '6.6 Sent Napa County code compliance complaint — Atlas Peak, December 14, 2026 (emails 1 to 3 of 3)', ['1a2787bd04189f7f', '1a2787beb530c8a3', '1a2787b092d180fa'])
sections[-1] = (sections[-1][0], sections[-1][1], sections[-1][2] + '<h3>The complaint PDF as attached</h3><pre>' + html.escape(clean(strip_pagenums(open(f'{A}/sent_01_Napa_County_Code_Compliance_Complaint.txt').read()))) + '</pre>')
add_email('s67', '6.7 Sent CDFW complaints — 3149 Vichy Avenue (December 14, 2026, 1:13 AM PT) and oak woodland and pond (December 14, 2026, 10:55 PM PT)', ['1a273d3cd4f059b6', '1a2787bf563adad4'])
sections[-1] = (sections[-1][0], sections[-1][1], sections[-1][2] + '<h3>The CDFW complaint PDF as attached (oak woodland and pond)</h3><pre>' + html.escape(clean(strip_pagenums(open(f'{A}/sent_02_CDFW_Complaint.txt').read()))) + '</pre>')
add_email('s68', '6.8 Sent CalEPA complaint — 3149 Vichy Avenue, December 14, 2026, 1:13 AM PT', ['1a273d3a9fd0deaf'])
add_email('s69', '6.9 Sent State Water Board complaint — pond on APN 032-120-032, December 14, 2026, 10:55 PM PT', ['1a2787bfdf343d63'])
sections[-1] = (sections[-1][0], sections[-1][1], sections[-1][2] + '<h3>The State Water Board complaint PDF as attached</h3><pre>' + html.escape(clean(strip_pagenums(open(f'{A}/sent_03_State_Water_Board_Complaint.txt').read()))) + '</pre>')
add_email('s610', '6.10 Sent Assessor letters — 3149 Vichy Avenue (December 14, 2026, 1:12 AM PT) and vines on APN 032-160-084 at $0 (sent to PBES December 14, 2026, 10:53 PM PT)', ['1a273d38764042f0', '1a2787ab6e83dcc1'])
sections[-1] = (sections[-1][0], sections[-1][1], sections[-1][2] + '<h3>The Assessor letter PDF as attached</h3><pre>' + html.escape(clean(strip_pagenums(open(f'{A}/sent_04_Letter_to_Napa_County_Assessor.txt').read()))) + '</pre>')
add_email('s611', '6.11 Sent email to Teresa Bledsoe (PBES) — parcel breakdown, December 15, 2026, 6:18 PM PT', ['1a27ca509811d5f0'])
add_email('s612', '6.12 Sent emails to Thomas Zeleny and FPPC Advice — December 12, 2026', ['1a2679f2ba2a8589', '1a26b923b7d5365e'])
add_email('s613', '6.13 Sent records request to the Agricultural Commissioner — 3149 Vichy Avenue, December 14, 2026', ['1a273c64b6c29535', '1a2762df5b91fecb'])

add_text_doc('s614', '6.14 Prepared 3149 Vichy Avenue multi-agency complaint package (December 12, 2026): filing index, complaints to the Agricultural Commissioner / DPR, U.S. EPA Region 9, and CSLB / Labor Commissioner, and the Assessor and PBES versions in the package', open(f'{A}/vichy_package.txt').read())
sections.insert(0+len(sections), sections.pop())

RESTORED = r"""6.15 Facts restored from earlier master reports and the canonical inventory

This section puts back facts that earlier reports and inventories had but later versions left out. None of it is a new ask.

A. County payments to the waste haulers, by year (from master v1).

Vendor                          2021          2022          2023          2024          2025          2026      Total
NRWS (#20269, 755 lines)  $117,892.60  $175,614.70  $170,404.92  $192,437.32  $254,253.73  $302,644.27  $1,213,247.54
NCRWS (#20263, 525 lines)  $42,561.67  $108,838.20   $79,107.47  $105,087.26  $118,673.49  $112,222.91    $566,491.00
Combined (1,280 lines)    $160,454.27  $284,452.90  $249,512.39  $297,524.58  $372,927.22  $414,867.18  $1,779,738.54

In FY24 through FY27 the County also paid $224,351.00 in franchise and solid waste fees.

B. Vacant Read / Circle R / P06-01508 roster parcels at Atlas Peak (from master v1 and the canonical inventory). These are listed as context for the P06-01508 permit land. They are not pleaded as violation parcels.

032-550-015: 22.65 ac vacant rural land, 0.00 ac vines, assessed $54,693. Subject to the P06-01508 groundwater and Condition 6 obligations.
032-550-016: 29.51 ac vacant rural land, 5.28 ac of approved P06-01508 land unplanted, assessed $174,592.
032-550-017: 23.17 ac, 11.29 ac P06-01508 land, assessed $606,557.
032-550-021: about 193 to 206 ac of P06-01508 contract land, assessed $94,393.
057-090-085-000: 15.29 ac vacant, adjacent, corridor inventory.

C. Deed numbers from the canonical inventory records list (Assessor-Recorder certified copies).

2024-0000405: January 10, 2024, on 032-120-027 (White Rabbit, co-managed by Brandt Mori).
2025-0008571: June 20, 2025, on 049-010-037.
2025-0014126: October 9, 2025, on 032-160-089.

D. Tree protection ordinance in the County's agency complaint pack.

Napa County's 2019 Water Quality and Tree Protection Ordinance (Ord. No. 1438), NCC section 18.108.020(C) (70 percent canopy retention) and 18.108.020(D) (3:1 mitigation in the AW zone), applies to compliance with P06-01508 on the Vinedos AP LLC lots.

E. Network parcels and figures from the repo reports (DEEP_PARCEL_VIOLATIONS, CANONICAL_CODE_AND_PARCEL_INVENTORY, E3, E7, E11) that later versions left out.

061-151-008, 332 Troon Dr, Napa: Alfredo and Brenda Pedroza residence and Pedroza Consulting (deed 2023-0009358). Assessed $1,582,609. Assessor lists 1 building of 2,211 sq ft; County GIS shows 1 building of 3,238 sq ft.
061-161-011, 150 Silverado Springs Dr, Napa: Alfredo and Brenda Pedroza residence 2023 to 2025 (deed 2023-0010217, sold by 2025-0004867). Assessed $1,547,850. Assessor lists 2,211 sq ft; GIS shows 3,234 sq ft.
007-065-005, 46 Winedale Ln, Napa: Janet Llamas and Ricardo Dominguez (deeds 2018-0009612, 2018-0009613). Assessed $904,087. City of Napa RS 5 zoning.
058-602-047, 544 Wetlands Edge Rd, American Canyon: Blessed Futures, LLC (Leodegario Flores Martinez, deed 2025-0000026). Assessed $999,600. Single-family home, 3,332 sq ft.
035-480-008, Solano Ave (vacant), Napa: Thriving Vineyards, LLC (Flores Rev Living Trust, deed 2023-0003168). Assessed $116,056. City of Napa RI 4 zoning; 59.3 ft from the Salvador Collector stream.
Residential parcels from Pedroza Form 700s, disclosed: 2433 Flagstone Dr (007-352-009, $882,542, disclosed 2016 to 2024); 1925 Trinity Way (038-451-022, $735,843, deed 2022-0014056, disclosed 2016 to 2022); 3665 Parrett Ave (038-355-003, $615,803, disclosed 2016).
Michael Wolf Vineyard Services, Inc. (now Bianco Winegrowing): 93 California DLSE labor violations ($11,131 assessed, $10,485 paid); PPP loan $1,261,000 approved, $1,273,540.90 forgiven (206 jobs).
NRWS (major donor) gave $224,629.75 statewide from 2015 to 2025, including $4,900 to Pedroza on November 12, 2021.
UVDS: County contracts of $224,351 (FY24 to FY27) plus a $187,429 budget adjustment (22-2221), and the quitclaim releasing the County interest in Clover Flat (23-464).
Old Sonoma Rd surplus sale history: August 31, 2016 contract 170409B with M.I.G., Inc., $285,721, housing master plan; August 27, 2019 R-2019-108 accepted the sole $7,500,000 bid from Caritas Related, LLC.
032-120-032 (4300 Atlas Peak, Mori): assessed land $2,741,650, improvements $670,000, deed 2025-0005408.
"""
add_text_doc('s615', '6.15 Facts restored from earlier master reports and the canonical inventory', RESTORED)
sections.insert(len(sections), sections.pop())

add_text_doc('s616', '6.16 Napa County Public Records Act Request 26-2133, oath-of-office demand and reporting questionnaire (submitted December 12, 2026, 1:03 PM PT), with its 91 listed conflict-of-interest, Form 700, land and permit matters', open('/tmp/pog_wt/research/filings_2026-12-12/cpra_26-2133_oaths_questionnaire.md').read())


RESTORED_SWEEP = r"""6.17 All-Code and All-Real-Estate Sweep Restorations (December 18, 2026)

This section restores every remaining real network parcel, parent APN, deed, well permit, and P06-01508 EIR parcel record found in the workspace and pedroza-open-graph repository sweep that was not yet in v4.

A. Missing Network, Parent, and Easement APNs Restored (4 APNs)
- 032-080-073: Retired parent APN for Circle R Ranch LLC / Peter Read parcel 032-550-022; carries Ag Irrigation well WCR0174142 (permit E06-01169, completed September 8, 2006, 810 ft, 200 GPM).
- 040-050-031: Prior APN for 061-140-016 (2112 Monticello Rd, Brandt Mori / Silver Trail Ventures LLC); carries legacy pre-1991 wells (1964, 1980, 1991) with zero MST Groundwater Permits in 31 PBES records.
- 046-610-019 (and 046-610-020): Trinitas Realty LLC avigation easement parcels approved alongside PHG Napa LLC (046-610-009) on a 5-0 YES vote by Alfredo Pedroza without recusal (BOS minutes 4423.txt).
- 049-010-012: Prior APN for 049-010-037 (2119 Monticello Rd, La Amistad, Alfredo Pedroza); carries 1998 well permit 96-10781 and August 11, 2020 County groundwater correspondence to prior owners Robert M. and Janice M. Lee.

B. Missing Deeds and Recorded Instruments Restored (7 Deeds)
- 2015-0018149: Circle R Ranch LLC (Peter Read) vesting deed.
- 2015-0018151: Foss Valley Ranch LLC (Peter Read) vesting deed.
- 2016-0015038: June 21, 2016 deed on Pedroza Form 700 residential parcel 038-355-003 (3665 Parrett Ave, disclosed 2016).
- 2022-0002258: February 2022 substitution and reconveyance of the Peter Read $1.7M carryback deed of trust (replaced by Altamura financing 2022-0002259).
- 2023-0003167: Flores Revocable Living Trust to Thriving Vineyards, LLC deed on 046-351-011 (2110 Penny Ln, $4,458,394).
- 2023-0003169: Flores Revocable Living Trust to Thriving Vineyards, LLC deed on 047-280-022 (1190 Bayview Ave, $2,440,775).
- 2023-0012936: September 6, 2023 deed on Pedroza Form 700 residential parcel 007-352-009 (2433 Flagstone Dr, disclosed 2016-2024).

C. Missing Well Permit Restored (1 Permit)
- E06-01169: Napa County well permit for Circle R Ranch LLC Ag Irrigation well WCR0174142 (completed September 8, 2006, 810 ft, 200 GPM) on retired APN 032-080-073 (maps to 032-550-022).

D. P06-01508 Circle S Ranch Final EIR Pre-Reparcelization Parcel List (21 APNs, 40 Proposed Vineyard Blocks, 1,593-Acre Holding)
Source: P06_01508_PBES_ENVR_5_2_2024_032_550_014_000_CIRCLE_S_RANCH_LLC_PLANNING__806993.pdf (491 pp., Figure 4 on pp. 7, 15, 245, 270):
032-080-032, 032-080-061, 032-080-062, 032-080-063, 032-080-064, 032-080-065, 032-080-066, 032-080-067, 032-080-068, 032-080-069, 032-080-070, 032-080-071, 032-080-072, 032-080-073, 032-080-074, 032-080-075, 032-080-076, 032-160-069, 032-160-070, 032-160-071, 032-160-072.
"""
add_text_doc('s617', '6.17 All-Code and All-Real-Estate Sweep Restorations (December 18, 2026)', RESTORED_SWEEP)

doc = f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{intro}\n' + '\n'.join(s[2] for s in sections) + '</body></html>'
open(f'{OUT}/appendix6.html', 'w').write(doc)
HTML(f'{OUT}/appendix6.html', base_url=OUT).write_pdf(f'{OUT}/appendix6.pdf')
print('appendix pages', len(PdfReader(f'{OUT}/appendix6.pdf').pages))
