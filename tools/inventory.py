#!/usr/bin/env python3
"""Build inventory/Napa_Supervisors_COI_and_Form700_Inventory_v<VER>.{json,md}.

Source: complaints/2026-12-05/*.md at commit SRC_SHA. Redaction: no requester
address, no family-home street address (APN 049-250-009 by APN only), requester
never cited as a source.
"""
import json, re, sys, pathlib, datetime

VER = "1.0"
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC_SHA = "bcc2ab6a7a439fe00cf15be88588a94b76190af8"   # integrate/2026-12-11 scrub commit (main after merge)
MAIN_SHA = "5d9f39372b7a13677d5e63d8b82fe31024a56287"  # pedroza-open-graph origin/main
OGP_SHA = "f56f00c94f439acbceee5c3cba808600765289fe"   # object-graph-public HEAD (ls-remote)
P = f"complaints/2026-12-05/complaint_pedroza_DRAFT_2026-12-05.md@{SRC_SHA[:9]}"
M = f"complaints/2026-12-05/complaint_murray_DRAFT_2026-12-05.md@{SRC_SHA[:9]}"

PED = ("Alfredo Pedroza", "Former Supervisor, District 4, Napa County (Jan 2015 – Jan 6, 2025); "
       "former Chair MTC and BAHFA; former NVWMA director; UVWMA director; NVTID Local Governing Committee 2019–2024")
MUR = ("Michael Alan Murray", "Former Member, Napa County Assessment Appeals Board (CPA seat, Jul 10, 2018 – Dec 31, 2023; "
       "Category 1 designated filer); City of Napa Planning Commissioner (inferred § 87200); treasurer, FPPC 1374964")

def item(id, who, track, grade, title, sol, statutes, elements, records, confirm, inferred=None, land=None):
    o, r = who
    return dict(id=id, official=o, role=r, track=track, grade=grade, title=title, sol_deadline=sol,
                statutes=statutes, elements=elements, primary_records=records,
                confirming_record_needed=None if grade == "A" else confirm,
                inferred_flags=inferred or [], land_nexus=land)

ITEMS = [
 item("COI-PEDROZA-001", PED, "COI", "B",
  "Deciding vote (3–2) on Walt Ranch appeal, File 21-1269, while holding interests in the adjoining Vinedos AP LLC parcels",
  "2026-12-14 (Gov. Code § 91000.5; commenced only by service of probable-cause hearing notice, § 83115.5). Tolling claim under § 91000.5(b) for fraudulent concealment: +62 to +108 days (2027-02-14 to 2027-04-01). Dec 1, 2021 evidence ruling: 2026-12-01, EXPIRED unless tolled.",
  ["§ 87100", "§ 87103(a)", "§ 87103(b)", "§ 87103(c)", "§ 87103(d)", "§ 87103 (final para.)",
   "2 CCR 18700", "2 CCR 18701", "2 CCR 18702.1", "2 CCR 18702.2(a)(7)", "2 CCR 18702.3", "2 CCR 18702.5", "§ 91000.5(b)"],
  [{"element": "Public official", "fact": "Sitting Supervisor and Board Chair, Dec 14, 2021 (Legistar)"},
   {"element": "Made / participated in a governmental decision", "fact": "Yes vote on File 21-1269, 3–2 (Pedroza, Ramos, Gregory / Dillon, Wagenknecht); motion fails without him. Also presided at Nov 23, 2021 pre-hearing and signed Dec 1, 2021 evidence ruling"},
   {"element": "Financial interest — personal finances (§ 87103 final para.; 18702.5)", "fact": "Poppy Bank DOT 2021-0031857 on his then-home (APN 061-151-008), recorded Oct 12, 2021, same day as Poppy DOT 2021-0031848 on the Vinedos parcels; counsel's Feb 25, 2022 letter: he 'did also serve as a guarantor on the loan' (ENF pp. 240, 242)"},
   {"element": "Financial interest — business position (§ 87103(d))", "fact": "Signed six Vinedos AP LLC checks (Nos. 1126, 1128–1132), dated Dec 10, 2021, ~$19,700 to County of Napa, 4 days before vote (ENF pp. 271–276); counsel: 'name was also on the corporate checking account' (ENF p. 242)"},
   {"element": "Financial interest — investment/real property (§ 87103(a),(b))", "fact": "2021 Annual Form 700 Sch. A-2: Vinedos AP LLC 'Over $1,000,000', acquired 1/29/21, reported disposed 11/1/21; parcels APN 032-160-072, -084 to -088"},
   {"element": "Reasonably foreseeable (18701)", "fact": "Own Feb 14, 2022 email to FPPC: Vinedos 'owns adjacent land to the Walt Ranch project'"},
   {"element": "Material — 500-ft rule (18702.2(a)(7))", "fact": "County GIS parcels_public layer 0, EPSG:3310: APNs 032-160-072, -084, -087, -088 at 0 ft (shared boundary) with File 21-1269 parcels 032-490-013/-015/-016/-017; -086 at 1,217.5 ft; -085 at 1,632.7 ft"},
   {"element": "No public-generally / legally-required exception (18703; § 87101)", "fact": "Effect confined to a handful of adjoining parcels; motion carried without rule of necessity"}],
  ["Legistar Matter 3520, Event 967, EventItem 90047 (File 21-1269)", "Recorder Doc 2021-0018502 (grant deed), 2021-0018503 (carryback DOT $1,700,000)",
   "Recorder Doc 2021-0031848, 2021-0031857 (Poppy Bank DOTs, Oct 12, 2021)", "Recorder Doc 2023-0001471 (reconveyance, Jan 23, 2023)",
   "FPPC CPRA ENF-2026-220 pp. 7–37, 240–242, 271–276", "FPPC CPRA 2026-328 (Feb 7–18, 2022 advice email chain)",
   "2021 Annual Form 700 (signed Mar 31, 2022) Sch. A-2", "FPPC Case 2022-00267", P + " ¶¶ 7–17, 20–25"],
  "Poppy Bank loan file and guaranty showing the guaranteed loan is the Oct 12, 2021 Poppy loan secured on the Vinedos parcels and his home (FPPC can compel)",
  ["Continuing beneficial interest after Nov 1, 2021 inferred from Dec 10 checks and 2025 Pedroza↔Vinedos deeds (inferred)",
   "2021 parcel lines same as current GIS layer (inferred from unchanged CurrentDocumentNumber 2021-0018502)"],
  "Vinedos parcels share boundary with Walt Ranch ECPA P11-00205 parcels; decision on erosion-control mitigation for adjoining vineyard conversion"),

 item("COI-PEDROZA-002", PED, "COI", "B",
  "Failed to publicly identify the Vinedos interest and leave the room (Dec 14, 2021); later Walt Ranch recusals with no identification of the interest",
  "2026-12-14 (Dec 14, 2021 act); 2027-02-08, 2027-03-01, 2027-04-19, 2027-05-17, 2027-07-12 (later recusals)",
  ["§ 87105", "2 CCR 18707"],
  [{"element": "§ 87200 filer", "fact": "County supervisor"},
   {"element": "Financial interest in a decision at a public meeting", "fact": "As in COI-PEDROZA-001"},
   {"element": "Failed to identify, recuse and leave", "fact": "Dec 14, 2021: voted. Jul 12, 2022 (File 22-1388, Event 1065, EventItem 180282): recusal announced by County representative 'out of an abundance of caution', no interest identified. May 17, 2022 (File 22-1043, EventItem 155481): 'Alfredo Pedroza recused' only"}],
  ["Legistar EventItem 90047, 155481, 180282", "Files 21-1269, 22-448, 22-534, 22-605, 22-1043, 22-1388; Resolution R-2022-101", P + " ¶¶ 13, 19"],
  "Granicus video / minutes for Feb 8, Mar 1, Apr 19, 2022 showing what, if anything, he said when recusing (Dec 14, 2021 element turns on COI-PEDROZA-001's record)",
  [], "Same Walt Ranch / Vinedos adjacency as COI-PEDROZA-001"),

 item("COI-PEDROZA-003", PED, "COI", "C",
  "Personal loans while in office from George Altamura Sr. (7 instruments, Jan 2023 – Dec 2024) and Robert & Janice Lee Trust (Jan 19, 2024)",
  "Each loan date + 5 years: 2028-01-10 through 2029-12-19",
  ["§ 87460(c)", "§ 87461", "§ 87462", "§ 87100", "§ 87103(c)", "§ 82030(a)", "§ 89503"],
  [{"element": "Elected officer", "fact": "Supervisor throughout 2023–2024"},
   {"element": "Personal loan received between election and leaving office", "fact": "Altamura DOTs 2023-0000320 (Jan 10, 2023), 2023-0002560 (Feb 16, 2023), 2023-0010218 (Jul 12, 2023), 2024-0010562 (Jul 26, 2024), 2024-0014343 and 2024-0014344 (Oct 10, 2024), 2024-0018643 (Dec 19, 2024); Lee Trust DOT 2024-0000793 (Jan 19, 2024)"},
   {"element": "Lender has a contract with the County (§ 87460(c))", "fact": "OPEN — vendor master / contracts not yet produced (County CPRA 26-1951, City 26-771 pending)"},
   {"element": "Not a financial-institution loan on public terms", "fact": "Private individual / family trust lenders; Form 700 reports 12%, 12-month Altamura terms"},
   {"element": "§ 87461 written-terms requirement", "fact": "OPEN — notes not in hand"}],
  ["Recorder Docs listed in elements", "2023 Annual and Feb 27, 2025 Form 700 Sch. B (Altamura on 1200 Jefferson, 1207 Coombs; Lee Trust on 2119 Monticello)",
   "Federal grand jury subpoena USAO 2021R00859-160 items 6–9 (records demand only)", P + " ¶¶ 44–48"],
  "Napa County vendor master / contracts, leases, franchises or development agreements with Altamura persons/entities or the Lee Trust, 2023 – Jan 6, 2025 (County CPRA 26-1951)",
  ["Jefferson and Coombs loans are personal (vs. LLC-only) turns on any personal guarantee (inferred)",
   "§ 87462 gift conversion of Jefferson loan by ~Jan 2028 (inferred)"],
  "Loans secured by Napa parcels incl. APN 049-250-009 and LLC-held 1200 Jefferson / 1207 Coombs"),

 item("COI-PEDROZA-004", PED, "COI", "C",
  "NVTID budget and 10-year renewal votes while Pacific Hospitality Group (owner, The Meritage Resort) was a $10,000+ source of income",
  "2027-06-21; 2028-06-27; 2029-10-15; 2029-12-17",
  ["§ 87100", "§ 87103(c)", "2 CCR 18701", "2 CCR 18702.1", "2 CCR 18702.3", "2 CCR 18703"],
  [{"element": "Public official", "fact": "Supervisor; County member, NVTID Local Governing Committee 2019–2024 (PRA 26-1612)"},
   {"element": "Participation", "fact": "Jun 21, 2022 File 22-1167 seconded + yes (EventItem 173972); Jun 27, 2023 File 23-1070 yes; Oct 15, 2024 File 24-1264 yes; Dec 17, 2024 File 24-2109 moved + yes (EventItem 448115)"},
   {"element": "Source of income ≥ $500 within 12 months", "fact": "Form 700 Sch. A-2 lists PHG as $10,000+ source every annual 2017–2024"},
   {"element": "Reasonably foreseeable material effect on source", "fact": "OPEN — June 5, 2024 Management District Plan lists The Meritage as assessed business; assessment share and PHG ownership 2022–2024 not established"},
   {"element": "No public-generally exception", "fact": "OPEN legal question (18703)"}],
  ["Legistar EventItems 173972, 448115; Files 22-1167, 23-1070, 24-1264, 24-2109", "Form 700 Sch. A-2 2017–2024", "Management District Plan Jun 5, 2024", "City of Napa Res. 398-2024", "FPPC Advice Letter A-17-117", P + " ¶¶ 49–52"],
  "NVTID petition/ballot file showing The Meritage's assessment share and the public-generally analysis",
  ["NFV II units may be PHG-granted equity (inferred)"], None),

 item("COI-PEDROZA-005", PED, "COI", "B",
  "Former § 84308: presided and voted on UVWMA Resolutions 22-06/22-07 (UVDS franchise assignment) within 12 months of $2,500 from UVDS COO; no disclosure, never returned",
  "2027-10-17 (administrative); civil/criminal expired 2026-10-17",
  ["former § 84308(c)", "former § 84308(d)", "former 2 CCR 18438.3"],
  [{"element": "Officer of an agency covered by former § 84308", "fact": "UVWMA director/presiding officer; JPA with appointed directors"},
   {"element": "Entitlement-for-use proceeding", "fact": "Franchise-assignment consent, Oct 17, 2022"},
   {"element": "> $250 from party or agent within 12 months", "fact": "Pestoni (UVDS COO) $2,500 on Nov 8, 2021 (343 days before) per Form 460 Sch. A"},
   {"element": "Participated without disclosure / no timely return", "fact": "Minutes record no disclosure or recusal; committee exports Jul 2019–2023 show no return"}],
  ["UVWMA minutes Oct 17, 2022", "FPPC 1374964 Form 460 Sch. A", "Registrar of Voters CampaignDocs exports", P + " ¶¶ 56–58"],
  "Form 460 Sch. A line showing contributor's occupation/employer (UVDS) and UVWMA staff report naming applicant representatives",
  ["Contributor and presenter (Christy Abreu / Pestoni) are the same person (inferred)"], None),

 item("COI-PEDROZA-006", PED, "COI", "C",
  "Former § 84308: as NVWMA chair moved/presided on Napa Recycling contracts (Feb 3 and May 5, 2022) within 12 months of NRWS's unreturned $4,900",
  "2027-02-03; 2027-05-05",
  ["former § 84308(c)", "former § 84308(d)"],
  [{"element": "Covered officer", "fact": "NVWMA chair; JPA with appointed directors"},
   {"element": "Proceeding", "fact": "Feb 3, 2022 rate-review contract (moved); May 5, 2022 one-year NROWS contract extension (File 22-888; minutes File 22-1057)"},
   {"element": "> $250 from party within 12 months", "fact": "NRWS $4,900, Oct 31, 2021 (Form 461, CalAccess 1304124) / Nov 12, 2021 (Form 460)"},
   {"element": "NRWS is party/participant (same source as NROWS)", "fact": "OPEN — common ownership and management not yet documented"}],
  ["CalAccess filer 1304124 Form 461", "NVWMA Files 22-888, 22-1057", P + " ¶¶ 59–60"],
  "Secretary of State filings for NRWS and NROWS plus NVWMA staff reports establishing common ownership / party status",
  ["Michael Murray, CFO of both companies and treasurer of 1374964, stood on both sides (fact); single-source status (inferred)"], None),

 item("F700-PEDROZA-001", PED, "FORM_700", "C",
  "2021 Annual Form 700: Vinedos disposal date (11/1/21) and absence of continuing business position contradicted by Dec 10, 2021 check signing",
  "≈2027-04-01 (filed Apr 1, 2022, on information and belief); PC 118 completion run ended 2026-03-31",
  ["§ 87203", "§ 87206(e)", "§ 87207", "2 CCR 18723", "Pen. Code § 118"],
  [{"element": "Required statement", "fact": "2021 Annual, signed Mar 31, 2022"},
   {"element": "Reportable interest", "fact": "Vinedos AP LLC investment and parcels"},
   {"element": "Inaccurate information", "fact": "OPEN — turns on whether interest/position continued past Nov 1, 2021; op. agreement effective Nov 1, 2021 transmitted as 'Modified', original not produced (ENF pp. 163–198); Altamura DOT 2022-0002256 (Feb 2, 2022) states trustor address as his then-home"}],
  ["2021 Annual Form 700", "ENF-2026-220 pp. 163–198, 242, 271–276", "Recorder Doc 2022-0002256", P + " ¶¶ 26–27"],
  "Original Vinedos AP LLC operating agreement, Nov 1, 2021 assignment, and Poppy Bank signature card", [], "Vinedos parcels adjoining Walt Ranch"),

 item("F700-PEDROZA-002", PED, "FORM_700", "B",
  "Leaving Office / 2024 Annual (Feb 27, 2025) and GSA 2024 Annual (Apr 2, 2025) omit real property APN 049-250-009 acquired Dec 19, 2024",
  "2030-02-27; 2030-04-02; PC 118 at least 2029-02-27",
  ["§ 87204", "§ 87206", "§ 82033", "2 CCR 18723", "§§ 87300, 87302 / 2 CCR 18730 (GSA code)", "Pen. Code § 118"],
  [{"element": "Statement required covering the period", "fact": "Supervisor leaving-office statement, period Jan 1, 2024 – Jan 6, 2025, filed Feb 27, 2025 09:37"},
   {"element": "Interest in Napa real property ≥ $2,000 during period", "fact": "Grant deed Doc 2024-0018642 (Dec 19, 2024) to Alfredo and Brenda Pedroza, APN 049-250-009; 2026–27 roll value $1,670,000"},
   {"element": "Not disclosed", "fact": "Sch. B lists exactly four properties (1827 Clay, 1207 Coombs, 1200 Jefferson, 2119 Monticello); APN 049-250-009 absent; same on Apr 2, 2025 GSA statement"},
   {"element": "Personal-residence exclusion (§ 87206(f)) inapplicable", "fact": "Principal residence on Dec 19, 2024 was the house bought Jul 12, 2023 (Doc 2023-0010217), sold Apr 8, 2025 (Doc 2025-0004867); APN 049-250-009 under permits E25-00067, BR25-00751-ADD, BR25-00818-DMO from Feb 2025; deeded to Vinedos AP LLC Oct 15, 2025 (Doc 2025-0014380); no homeowners' exemption on 2026–27 roll"}],
  ["Recorder Docs 2024-0018642, 2023-0010217, 2025-0004867, 2025-0014380", "Napa County 2026–27 secured roll APN 049-250-009 (Doc 2025R0014380)", "Accela E25-00067, BR25-00751-ADD, BR25-00818-DMO",
   "Form 700 filed Feb 27, 2025 (FPPC CPRA 2026-328)", "GSA 2024 Annual filed Apr 2, 2025", P + " ¶¶ 28–33"],
  "Certified copy of Doc 2024-0018642 (grantee vesting, transfer tax)", [], "APN 049-250-009, 1.43 ac, Napa County"),

 item("F700-PEDROZA-003", PED, "FORM_700", "B",
  "Same statements omit the George Altamura Sr. loan secured by APN 049-250-009 (Doc 2024-0018643)",
  "2030-02-27; 2030-04-02",
  ["§ 87204", "§ 87207(a)(5)", "§ 82030(a)", "§ 82030(b)(8)"],
  [{"element": "Loan is income", "fact": "§ 82030(a); private individual lender outside § 82030(b)(8)"},
   {"element": "Loan ≥ $500 from a Napa source outstanding in period", "fact": "DOT Doc 2024-0018643, Dec 19, 2024, beneficiary George Altamura Sr."},
   {"element": "Not reported", "fact": "Sch. C Part 2 blank; Sch. B has no entry for the parcel. Same page reports Altamura loans on 1200 Jefferson and 1207 Coombs (knowledge)"}],
  ["Recorder Doc 2024-0018643", "Form 700 filed Feb 27, 2025 Sch. B, Sch. C Part 2", "GSA 2024 Annual Apr 2, 2025", P + " ¶¶ 34–35"],
  "Certified copy of Doc 2024-0018643 (face amount, rate, term, trustors)", [], "APN 049-250-009"),

 item("F700-PEDROZA-004", PED, "FORM_700", "B",
  "2023 Annual, Feb 27, 2025 and Apr 2, 2025 statements omit Altamura loan secured by the former principal residence (Doc 2023-0010218)",
  "2029-04-02; 2030-02-27; 2030-04-02",
  ["§ 87203", "§ 87204", "§ 87207(a)(5)", "§ 82030(a)"],
  [{"element": "Loan ≥ $500 from private Napa source", "fact": "DOT Doc 2023-0010218, Jul 12, 2023, borrowers Alfredo and Brenda Pedroza, beneficiary George Altamura Sr., same day as purchase deed 2023-0010217"},
   {"element": "Outstanding during each period", "fact": "Residence not sold until Apr 8, 2025 (Doc 2025-0004867)"},
   {"element": "Not reported", "fact": "Sch. C Part 2 blank on 2023 Annual (filed Apr 2, 2024, p. 13) and Feb 27, 2025 statement (p. 14)"}],
  ["Recorder Docs 2023-0010217, 2023-0010218, 2025-0004867", "2023 Annual Form 700", "Form 700 filed Feb 27, 2025", P + " ¶¶ 36–37"],
  "Certified copy of Doc 2023-0010218 and its reconveyance (amount; release date)", [], None),

 item("F700-PEDROZA-005", PED, "FORM_700", "B",
  "1207 Coombs St LLC (SOS 202354815808) and 1200 Jefferson St LLC (SOS 202354115779) not on Sch. A-2; properties misreported as direct holdings; Coombs acquisition date given as 02/16/23 and 02/16/24",
  "2029-04-02; 2030-02-27; 2030-04-02",
  ["§ 87203", "§ 87204", "§ 87206", "§ 87207(b)"],
  [{"element": "≥10% interest / business position in entity", "fact": "SOS records list Alfredo Pedroza and Benjamin Martinez as managers/members of both LLCs"},
   {"element": "Entity holds Napa real property", "fact": "Coombs: Doc 2023-0002559 (Feb 16, 2023) to the LLC; Jefferson: LLC is trustor on Altamura DOT 2023-0000320"},
   {"element": "Not disclosed / misreported", "fact": "2023 Annual and Feb 27, 2025 statement list both on Sch. B as direct holdings, no LLC on Sch. A-2; acquisition date 02/16/23 vs 02/16/24 on face"}],
  ["SOS 202354815808, 202354115779", "Recorder Docs 2023-0002559, 2023-0002560, 2023-0000320, 2024-0010562, 2025-0008570, 2026-0015800", "2023 Annual; Feb 27, 2025 statement", P + " ¶¶ 38–39"],
  "Certified SOS Articles and Statements of Information for both LLCs", [], "1207 Coombs St and 1200 Jefferson St, Napa"),

 item("F700-PEDROZA-006", PED, "FORM_700", "C",
  "La Amistad LLC (SOS 202462512686), organized by Pedroza Jun 1, 2024, on no statement",
  "2030-02-27; 2030-04-02",
  ["§ 87206", "§ 87207(b)"],
  [{"element": "Interest ≥10% or business position", "fact": "OPEN — Articles bear his e-signature as Organizer, principal office at his then-residence; no Statement of Information filed, so no member named"},
   {"element": "Entity operates on his land", "fact": "Ag Commissioner permit 2800140 names 2119 Monticello Rd site 'La Amistad Vyd.'; H-2A job order H-300-24354-556204 lists La Amistad LLC at 2119 Monticello Rd"},
   {"element": "Not disclosed", "fact": "Absent from 2024 Annual / leaving statement and Apr 2, 2025 statement"}],
  ["SOS 202462512686 Articles (Jun 1, 2024)", "Ag Commissioner permit 2800140", "DOL H-2A H-300-24354-556204", P + " ¶ 39 (La Amistad)"],
  "La Amistad LLC operating agreement / member records", ["Member interest inferred from organizer role, office address and land ownership (inferred)"], "2119 Monticello Rd vineyard"),

 item("F700-PEDROZA-007", PED, "FORM_700", "B",
  "1827 Clay St (APN 002-153-009) reported as his own holding with rental income after title passed to Napa Valle LLC (Dec 30, 2022); no disposal date; tenants 'None'; lender blank; 2119 Monticello rental sources 'None' against >$100,000",
  "2028-04-04 (2022 Annual); 2028-03-24 (GSFA AO); 2029-04-02; 2030-02-27; 2030-04-02",
  ["§ 87203", "§ 87204", "§ 87206", "§ 87207", "§§ 87300, 87302 / 2 CCR 18730 (GSFA code)", "Pen. Code § 118"],
  [{"element": "Required statements", "fact": "2022 Annual (Apr 4, 2023), GSFA assuming-office (rec'd Mar 24, 2023), 2023 Annual, Feb 27, 2025, Apr 2, 2025"},
   {"element": "Inaccurate entry", "fact": "Deed Doc 2022-0022799 conveyed parcel into Napa Valle LLC Dec 30, 2022; Napa Valle LLC's Sep 25, 2024 SOI names only the Flores Martinez trust; each later statement lists Clay St as his with rental income"},
   {"element": "Undisclosed tenants / lender", "fact": "Leases to Pearls Farm Labor Inc. (Doc 2022-0022802) and Artisan Cooperages Inc. (Doc 2022-0022804) recorded Dec 30, 2022; lender block blank vs. DOT 2022-0020191"}],
  ["Recorder Docs 2022-0020190, 2022-0020191, 2022-0022799, 2022-0022802, 2022-0022804, 2022-0022806, 2024-0018626, 2024-0018627", "Napa Valle LLC SOI Sep 25, 2024", "Ag Commissioner permit 2800140", P + " ¶¶ 40–42"],
  "Certified copy of Doc 2022-0022799 with documentary transfer tax statement (R&T § 11925(d) claim, if any)",
  ["Beneficiary of Doc 2022-0020191 is Flores Martinez trust (one compiled record says Redwood Credit Union)"], "1827 Clay St, Napa"),

 item("F700-PEDROZA-008", PED, "FORM_700", "A",
  "Supervisor leaving-office statement filed 22 days late (due Feb 5, 2025; filed Feb 27, 2025)",
  "2030-02-27",
  ["§ 87204"],
  [{"element": "Left § 87200 office", "fact": "'Date Left 01/06/2025' on statement; successor's oath endorsed Jan 6, 2025 (PRA 26-1612)"},
   {"element": "30-day deadline", "fact": "Due Feb 5, 2025"},
   {"element": "Filed late", "fact": "FPPC filed-date stamp 02/27/2025 09:37 AM"}],
  ["Form 700 filed Feb 27, 2025 (FPPC CPRA 2026-328)", "Napa County PRA 26-1612", P + " ¶ 43"], None),

 item("F700-PEDROZA-009", PED, "FORM_700", "B",
  "Other agency statements late: NVWMA leaving (28 days), GSA 2024 Annual (1 day), RCRC/GSCA assuming-office (65 days), GSFA/RCRC/GSCA leaving (27 days); 143 days total with F700-PEDROZA-008",
  "2029-03-25; 2030-01-30 to 2030-02-27; 2030-04-02",
  ["§§ 87300, 87302", "2 CCR 18730(b)(5)", "§§ 87202, 87204 (alternative)"],
  [{"element": "Designated filer under each agency code", "fact": "GSFA and GSCA codes designate 'Board Members, Alternates'; RCRC designation memoranda"},
   {"element": "Deadlines", "fact": "NVWMA due Jan 30, 2025; GSA due Apr 1, 2025; RCRC/GSCA AO due Mar 25, 2024; GSFA/RCRC/GSCA leaving due Jan 31, 2025"},
   {"element": "Filed late", "fact": "NVWMA Feb 27, 2025 09:38; GSA Apr 2, 2025 09:26; RCRC/GSCA AO stamped May 29, 2024; GSFA/RCRC/GSCA leaving Feb 27, 2025"}],
  ["Form 700s filed Feb 27, 2025 (two), Apr 2, 2025, May 29, 2024", "Legistar File 23-0490", P + " ¶ 43"],
  "RCRC's adopted conflict of interest code (GSFA, GSCA codes in hand)", [], None),

 item("F700-PEDROZA-010", PED, "FORM_700", "A",
  "2023 Annual: 'Brian Kane' listed as $10,000+ business-income source and as $250 gift source with address and business-activity fields blank",
  "2029-04-02",
  ["§ 87207", "2 CCR 18730"],
  [{"element": "Required identification of source", "fact": "Sch. A-2 and Sch. D require name, address, business activity"},
   {"element": "Fields omitted", "fact": "2023 Annual (filed Apr 2, 2024): Sch. D 'Warriors Game' tickets $250, Feb 10, 2023, address/business activity blank; Sch. A-2 source 'Brian Kane' unidentified"}],
  ["2023 Annual Form 700 Sch. A-2, Sch. D", P + " ¶ 55(b)"], None),

 item("F700-PEDROZA-011", PED, "FORM_700", "C",
  "Consulting business 'ap advisors llc' not accurately identified (only SOS entity of that name, 202206410198, has a different manager and address)",
  "2029-04-02; 2030-02-27; 2030-04-02",
  ["§ 87207", "2 CCR 18730"],
  [{"element": "Business entity accurately identified", "fact": "OPEN — SOS 202206410198 (formed Mar 3, 2022) lists Manhattan Beach address and different sole manager; no Napa FBN found in index search"}],
  ["SOS 202206410198", "2023 Annual; Feb 27, 2025 statement Sch. A-2", P + " ¶ 55(a)"],
  "Napa County FBN filing or SOS entity record linking 'ap advisors' to Pedroza (or certification of none)", [], None),

 item("F700-PEDROZA-012", PED, "FORM_700", "C",
  "RCRC assuming-office statement (May 29, 2024) omits 2119 Monticello Rd and Lee Trust loan, both recorded Jan 19, 2024",
  "2029-05-29",
  ["§§ 87300, 87302", "2 CCR 18730", "§ 87202 (alternative)", "Pen. Code § 118"],
  [{"element": "Interest held on assumption date (Feb 24, 2024)", "fact": "Docs 2024-0000792, 2024-0000793 recorded Jan 19, 2024; listed on 2024 Annual"},
   {"element": "Code category reaches the interest", "fact": "OPEN — GSCA code (Oct 16, 2023) Category 1 does not reach real property (not charged on GSCA seat); RCRC code not located"}],
  ["Form 700 AO stamped May 29, 2024", "Recorder Docs 2024-0000792, 2024-0000793", "GSCA COI code Oct 16, 2023", P + " ¶¶ 61–62"],
  "RCRC conflict of interest code (category for board members/alternates)", [], "2119 Monticello Rd"),

 item("COI-PEDROZA-007", PED, "COI", "EXPIRED",
  "Sep 18, 2018 seconded/voted 5–0 to prepare Redwood Grove Homes loan documents (Poppy Bank $13,725,000 construction commitment) while Poppy Bank was a $10,000+ source of income",
  "⌛ 2023-09-18 (5-year administrative period run; no tolling claimed)",
  ["§ 87100", "§ 87103(c)"],
  [{"element": "Participation", "fact": "Sep 18, 2018 Board vote; Resolution R-2018-150 (Nov 13, 2018)"},
   {"element": "Source of income", "fact": "Poppy Bank on 2018 Form 700 Sch. A-2"}],
  ["Board minutes Sep 18 and Nov 13, 2018", "2018 Form 700", P + " ¶ 69"], None),

 item("F700-MURRAY-001", MUR, "FORM_700", "B",
  "Loan from employer Napa Recycling and Waste Services, LLC (DOT Aug 6, 2020; released Oct 15, 2026) omitted from every Assessment Appeals Board statement while outstanding",
  "2027-03-31 (2021 Annual); 2028-04-04 (2022 Annual); 2029-03-26 (2023 statement); 2030-01-22 (Jan 22, 2025 amendments). 2020 Annual (filed Mar 27, 2021): ⌛ EXPIRED 2026-03-27",
  ["§ 82030(a)", "§ 82030(b)", "§ 87207(a)(5)", "§§ 87300, 87302", "2 CCR 18730"],
  [{"element": "Designated filer", "fact": "AAB Category 1 (full disclosure), Jul 10, 2018 – Dec 31, 2023"},
   {"element": "Loan is income, not commercial-lender exclusion", "fact": "DOT with assignment of rents to NRWS, his employer (a waste hauler), Docs 2020-0019043 / -001"},
   {"element": "Outstanding during each period", "fact": "Released Oct 15, 2026 (Doc 2026-0014890)"},
   {"element": "Not reported", "fact": "2020–2023 statements report NRWS salary on Sch. C; no loan on Sch. C Part 2"}],
  ["Recorder Docs 2020-0019043, 2020-0019043-001, 2026-0014890", "AAB Form 700s 2020–2023 incl. amendments (SouthTech DisclosureDocs)", "Stipulation 14-1317 (2016)", M + " ¶¶ 1–2, 8–9"],
  "Certified copy of Doc 2020-0019043 or the NRWS note showing principal ≥ $500", [], None),

 item("F700-MURRAY-002", MUR, "FORM_700", "A",
  "2023 statement reports NRWS income as $10,001–$100,000 (Mar 26, 2024 amendment) then over $100,000 (Jan 22, 2025 amendments); base filing had no Sch. C",
  "2029-03-26",
  ["§ 87207", "§§ 87300, 87302", "2 CCR 18730"],
  [{"element": "Required accurate income range", "fact": "Category 1 filer"},
   {"element": "Inaccurate on the face", "fact": "Mar 26, 2024 amendment $10,001–$100,000 vs. Jan 22, 2025 amendments over $100,000 for the same source and year; stood 10 months"}],
  ["AAB 2023 statement (Mar 26, 2024) and amendments (Mar 26, 2024; Jan 22, 2025)", M + " ¶¶ 3, 10"], None),
]

CLEARED = [
 {"official": "Alfredo Pedroza", "matter": "§ 84308 on Comcast $1,000 (Dec 6, 2022) vs. File 23-1545 MOU (Sep 12, 2023)", "reason": "Contribution predates Jan 1, 2023 amendment; 2 CCR 18438(a)"},
 {"official": "Alfredo Pedroza", "matter": "Hall (Walt Ranch applicant) $30,000 contributions 2018–2020", "reason": "Campaign contributions are not income (§ 82030(b)(1)); former § 84308 did not reach the Board"},
 {"official": "Alfredo Pedroza", "matter": "MTC/BAHFA/ABAG/NVTA awards 2019–2025 to his lenders, employer or clients", "reason": "None found; Ghilotti $13.2M Vine Trail contract competitively bid, he was absent"},
 {"official": "Alfredo Pedroza", "matter": "County CARES/ARPA/FEMA/CDBG and 2015–2024 road actions", "reason": "No winery, hospitality or donor recipient; no district tilt"},
 {"official": "Alfredo Pedroza", "matter": "GSFA assuming-office statement (rec'd Mar 24, 2023) timeliness", "reason": "Appointment recorded Mar 28, 2023 (File 23-0490); not late on record in hand"},
 {"official": "Alfredo Pedroza", "matter": "OLE Health (spouse's employer) items Jul 26, 2022 and Jul 18, 2023", "reason": "Recorded recusals (Files 22-1480, 23-1234)"},
 {"official": "Alfredo Pedroza", "matter": "JaM Cellars hangar lease File 22-1886 (Oct 18, 2022) / Altamura DOT 2022-0012691", "reason": "Ordinary seller financing of Uptown Theatre sale; no Altamura role in lease; $200 below threshold"},
 {"official": "Alfredo Pedroza", "matter": "Provecho Wine Company LLC as an entity", "reason": "Formed Jan 21, 2025, after leaving office"},
]

REFERRED_OPEN = [
 "Atlas Peak Road repaving / $1.31M Martin Brothers award (2023) along Vinedos parcels — 500-ft materiality if Vinedos interest continued (2023 minutes)",
 "East Central Paving (May 4, 2021, $5.25M) within 500 ft of then-residence APN 061-151-008 — later contract awards",
 "Meritage parking Agreement 8532 renewals after 2020",
 "Vinedos purchase price vs. assessed value; Circle R AAB penalty abatement File 25-182 (Mar 13, 2025)",
 "2022 Mendoza travel payer (Sch. E, 2022 Annual)",
 "Buyers in Trinity/Troon/Flagstone sales not on Sch. C (Docs 2022-0014056, 2023-0009358, 2023-0012936)",
 "NFV II / EET Napa dropped without disposal date",
 "Form 615 (May 15, 2025) 'AP Advisors' — § 87406.3 revolving door",
 "Murray: Local People for Balanced Leadership (FPPC 1449337) §§ 84101, 84103, 84211, 84302 — campaign track, outside COI/FORM_700",
 "Murray: AAB hearings Jul 2018 – Dec 2023 on NRWS or other income sources (§ 87100)",
]

NEXT = [
 {"for": ["COI-PEDROZA-001", "COI-PEDROZA-002"], "record": "FPPC: whether a § 83115.5 probable-cause hearing notice has been served in Case 2022-00267 charging Dec 14, 2021 — deadline 2026-12-14", "from": "FPPC Enforcement Division"},
 {"for": ["COI-PEDROZA-001"], "record": "Poppy Bank loan file and guaranty (DOTs 2021-0031848 / 2021-0031857)", "from": "FPPC subpoena"},
 {"for": ["F700-PEDROZA-001", "COI-PEDROZA-001"], "record": "Original Vinedos AP LLC operating agreement, Nov 1, 2021 assignment, Poppy signature card, check No. 1127", "from": "FPPC subpoena"},
 {"for": ["COI-PEDROZA-003"], "record": "County vendor master and contracts with Altamura persons/entities and Lee Trust, 2023 – Jan 6, 2025", "from": "Napa County CPRA 26-1951 (pending); City of Napa 26-771"},
 {"for": ["F700-PEDROZA-002", "F700-PEDROZA-003", "F700-PEDROZA-004", "F700-PEDROZA-007"], "record": "Certified copies: Docs 2024-0018642, 2024-0018643, 2023-0010218 (+ reconveyance), 2022-0022799 (+ DTT statement)", "from": "Napa County Recorder"},
 {"for": ["F700-PEDROZA-005"], "record": "Certified SOS Articles + SOIs: 202354815808, 202354115779", "from": "California Secretary of State"},
 {"for": ["COI-PEDROZA-006"], "record": "SOS filings NRWS / NROWS; NVWMA staff reports Feb 3 and May 5, 2022", "from": "SOS; NVWMA CPRA"},
 {"for": ["COI-PEDROZA-005"], "record": "Form 460 Sch. A line (occupation/employer) for Pestoni $2,500 Nov 8, 2021; UVWMA Oct 17, 2022 staff report", "from": "Napa County ROV; UVWMA CPRA"},
 {"for": ["F700-PEDROZA-009", "F700-PEDROZA-012"], "record": "RCRC conflict of interest code", "from": "RCRC CPRA"},
 {"for": ["COI-PEDROZA-004"], "record": "NVTID petition/ballot file and Meritage assessment share", "from": "Napa County CPRA"},
 {"for": ["F700-MURRAY-001"], "record": "Certified copy Doc 2020-0019043 / NRWS note", "from": "Napa County Recorder; FPPC subpoena"},
]

FORBIDDEN = [r"3149\s+Vichy", r"Vichy\s+Ave", r"Silverado Springs Dr", r"massoumi", r"Cyrus", r"complainant"]

def build():
    today = datetime.date.today().isoformat()
    doc = {"schema": "napa-coi-f700-inventory", "version": VER, "generated": today,
           "synced_commits": {"pedroza-open-graph@main": MAIN_SHA, "pedroza-open-graph@source-of-counts": SRC_SHA, "object-graph-public@HEAD": OGP_SHA},
           "grade_key": {"A": "proven on face of primary records", "B": "proven except one confirming record", "C": "turns on open fact/legal question", "EXPIRED": "past 5-year administrative SOL unless tolled"},
           "items": ITEMS, "checked_and_cleared": CLEARED, "referred_open_no_item": REFERRED_OPEN, "next_confirming_records": NEXT}
    blob = json.dumps(doc, indent=2, ensure_ascii=False)
    for pat in FORBIDDEN:
        if re.search(pat, blob, re.I):
            sys.exit(f"redaction check failed: {pat}")
    out = ROOT / "inventory" / f"Napa_Supervisors_COI_and_Form700_Inventory_v{VER}"
    pathlib.Path(str(out) + ".json").write_text(blob + "\n")
    pathlib.Path(str(out) + ".md").write_text(md(doc))
    return doc

def md(d):
    L = [f"# Napa County officials — Conflict of Interest and Form 700 inventory v{d['version']}", "",
         f"Generated {d['generated']}. Synced: " + "; ".join(f"`{k}` {v[:9]}" for k, v in d["synced_commits"].items()), "",
         "Grades: A proven on face of primary records · B proven except one confirming record · C turns on open fact/legal question · ⌛ EXPIRED past 5-year administrative period.", "",
         "## Summary", "", "| ID | Grade | Administrative deadline | Item |", "|---|---|---|---|"]
    for i in sorted(d["items"], key=lambda x: x["sol_deadline"][:10]):
        L.append(f"| {i['id']} | {i['grade']} | {i['sol_deadline'].split(' (')[0].split(';')[0]} | {i['title']} |")
    for o in ("Alfredo Pedroza", "Michael Alan Murray"):
        its = [i for i in d["items"] if i["official"] == o]
        L += ["", f"## {o}", "", f"*{its[0]['role']}*"]
        for i in its:
            L += ["", f"### {i['id']} — {i['title']}", "",
                  f"- **Track / grade:** {i['track']} / {i['grade']}",
                  f"- **Deadline:** {i['sol_deadline']}",
                  f"- **Statutes:** {', '.join(i['statutes'])}"]
            if i["land_nexus"]:
                L.append(f"- **Land nexus:** {i['land_nexus']}")
            L += ["", "| Element | Primary fact |", "|---|---|"] + [f"| {e['element']} | {e['fact']} |" for e in i["elements"]]
            L += ["", "**Primary records:** " + "; ".join(i["primary_records"])]
            if i["confirming_record_needed"]:
                L.append(f"\n**Confirming record needed:** {i['confirming_record_needed']}")
            if i["inferred_flags"]:
                L.append("\n**Inferred:** " + "; ".join(i["inferred_flags"]))
    L += ["", "## Checked and cleared", "", "| Official | Matter | Why cleared |", "|---|---|---|"]
    L += [f"| {c['official']} | {c['matter']} | {c['reason']} |" for c in d["checked_and_cleared"]]
    L += ["", "## Referred, open, no item assigned", ""] + [f"- {r}" for r in d["referred_open_no_item"]]
    L += ["", "## Next confirming records", "", "| Items | Record | From |", "|---|---|---|"]
    L += [f"| {', '.join(n['for'])} | {n['record']} | {n['from']} |" for n in d["next_confirming_records"]]
    return "\n".join(L) + "\n"

if __name__ == "__main__":
    d = build()
    print(len(d["items"]), "items;", {g: sum(1 for i in d["items"] if i["grade"] == g) for g in "A B C EXPIRED".split()})
