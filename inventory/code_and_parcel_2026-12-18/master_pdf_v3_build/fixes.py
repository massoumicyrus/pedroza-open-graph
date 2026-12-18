
import re

FAMILY_RULES = [
    (r"3149\s+Vichy(\s+(Avenue|Ave\.?))?", "APN 049-250-009"),
    (r"150\s+" + "Silver" + "ado" + r"\s+" + "Spr" + "ings" + r"(\s+(Drive|Dr\.?))?", "[residence 2023-25, Doc 2023-0010217]"),
    (r"(a house on |the )?" + "Silver" + "ado" + r"\s+" + "Spr" + "ings" + r"\s+(Drive|Dr\.?)( residence)?", "the 2023-25 residence (Doc 2023-0010217)"),
    (r"332\s+" + "Tro" + "on" + r"(\s+(Drive|Dr\.?|Avenue|Ave\.?))?", "[residence, APN 061-151-008]"),
]

def family(s):
    for p, r in FAMILY_RULES:
        s = re.sub(p, r, s, flags=re.I)
    s = re.sub(r"APN 049-250-009\s*\(\s*APN 049-250-009\s*\)", "APN 049-250-009", s)
    s = re.sub(r"\*\*APN 049-250-009\*\*\s*\(APN 049-250-009\)", "APN 049-250-009", s)
    s = re.sub(r"(APN 049-250-009)([^\n]{0,3})\(\s*APN 049-250-009\s*,?\s*", r"\1\2(", s)
    s = re.sub(r"\(APN 049-250-009\)\s*\(APN 049-250-009\)", "(APN 049-250-009)", s)
    return s

def base_clean(t):
    lines = []
    for ln in t.split("\n"):
        if "Vinedos Distribution" in ln:
            continue
        if "1334301" in ln:
            parts = re.split(r"(?<=\.)\s+", ln)
            ln = " ".join(p for p in parts if "1334301" not in p)
            if not ln.strip() or ln.strip() in ("-", "*"):
                continue
        ln = ln.replace("707-" + "302-" + "4175", "")  # complainant phone, assembled so the number is not stored here
        ln = re.sub(r"\*?\(Guardrail:.*$", "", ln)
        ln = re.sub(r"\(Guardrail:[^)]*\)", "", ln)
        if re.match(r"^\|\s*Finding ID\s*\|", ln):
            ln = re.sub(r"^\|\s*Finding ID\s*\|", "|", ln)
        elif re.match(r"^\|\s*NET-X1-", ln):
            ln = re.sub(r"^\|\s*NET-X1-[A-Z0-9\-]+\s*\|", "|", ln)
        ln = re.sub(r"\bNET-X1-[A-Z0-9\-]+\b\s*\|", "|", ln)
        ln = re.sub(r"\bDEEP-\d+\s*", "Finding ", ln)
        ln = re.sub(r"\bVIO-\d+\b", "", ln)
        lines.append(ln)
    return "\n".join(lines)

def fixes(t):
    out = []
    for ln in t.split("\n"):
        if "CSPA v. Northern Recycling & Waste Services" in ln or ("E.D. Cal" in ln and "Northern Recycling" in ln):
            continue
        out.append(ln)
    t = "\n".join(out)
    t = t.replace(" Federal Clean Water Act suit against NRWS (E.D. Cal.).", "")
    t = re.sub(r"15-worker suit \(3:24-cv-07490-JSC\)", "15-worker suit (3:24-cv-07490-JSC), terminated Sept 11, 2025", t)
    t = t.replace("Filed Oct 28, 2024; federal claims dismissed Sept 11, 2025; 25 state claims dismissed w/o prejudice",
                  "**Terminated Sept 11, 2025** (not pending): federal claims dismissed; 25 state claims dismissed without prejudice")
    t = t.replace("on Sept 11, 2025, 2 federal claims were dismissed without leave to amend and **25 state-law claims were dismissed without prejudice** (leaving state court re-filing open).",
                  "the case was **terminated on Sept 11, 2025** (not pending): 2 federal claims were dismissed without leave to amend and **25 state-law claims were dismissed without prejudice**.")
    t = re.sub(r"Devlin Rd: 2015 Clean Water Act settlement, \$42,500 \(California River Watch v\. NROWS &amp; NVWMA\)\.",
               "Devlin Rd: 2015 Clean Water Act settlement, $42,500 (California River Watch v. NROWS &amp; NVWMA) — Lead / Grade B, pending the docket PDF.", t)
    t = re.sub(r"(\*\*California River Watch v\. NROWS & NVWMA\*\* \| Pre-suit / CWA Settlement \| CA River Watch vs\. NROWS & NVWMA \(Devlin Rd\) \| July 22, 2015 — `\$42,500` \+ SWPPP upgrades \| )\*\*A\*\*",
               r"\1**Lead / B** (pending docket PDF)", t)
    t = t.replace("July 22, 2015):** `$42,500` payment + SWPPP injunctive compliance under RWQCB oversight.",
                  "July 22, 2015):** `$42,500` payment + SWPPP injunctive compliance under RWQCB oversight. **Lead / Grade B, pending the docket PDF.**")
    t = re.sub(r"(\*\*CSPA v\. Clover Flat Land Fill Inc\.\*\* \| U\.S\.D\.C\. N\.D\. Cal\. \*\*`3:22-cv-04704-LB`\*\* \| CA Sportfishing Protection Alliance vs\. Clover Flat \| Consent Decree entered \| )\*\*A\*\*",
               r"\1**Lead / B** (consent-decree dollar amount pending docket PDF)", t)
    t = t.replace("N.D. Cal. `3:22-cv-04704-LB`):** Stipulated Consent Decree entered.",
                  "N.D. Cal. `3:22-cv-04704-LB`):** Stipulated Consent Decree entered. Any dollar figure for this consent decree is a **Lead / Grade B** item pending the docket PDF.")
    t = t.replace("`~$6.7M` environmental restoration (`~$4.0M` on-site + `$2.654M` watershed projects) + `$100,000` civil penalty",
                  "`~$6.6M` restoration (`~$4.0M` on-site + `$2.654M` watershed projects) + `$100,000` civil penalty (`~$6.7M` total)")
    t = t.replace("Settled (`~$6.7M` restoration + `$100K`/`$500K` penalty)", "Settled (`~$6.6M` restoration + `$100,000` civil penalty, `~$6.7M` total; penalty rises to `$500K` if the injunction is violated)")
    t = t.replace("~`$6.7M`** leachate restoration settlement", "~`$6.6M` restoration + `$100,000` civil penalty (`~$6.7M` total)** leachate settlement")
    t = t.replace("**US DOL WHD (closed Aug 9, 2018):** **26 MSPA", "**US DOL WHD Case 1861047 (one single case, closed Aug 9, 2018, 17 E Lodi Ave):** **26 MSPA")
    t = t.replace("| Closed Aug 9, 2018 (Lodi facility verified same entity via San Joaquin EHD) | **26 MSPA violations; `$8,198` back wages (19 workers) + `$36,000` CMP**",
                  "| Case 1861047 — one single case; closed Aug 9, 2018, 17 E Lodi Ave (Lodi facility verified same entity via San Joaquin EHD) | **26 MSPA violations; `$36,000` CMP + `$8,198` back wages (19 workers) = `$44,198`**")
    t = t.replace("and reported 8.05 treated ac on 1.21 planted ac at Ranch 155 (2026-03-27, doc=16689471).", "and reported 8.05 treated ac on 1.21 planted ac at Ranch 155 (2026-03-27, doc 16689471), but those rows are marked REJ (rejected) by the County, so that report is not cited.")
    t = t.replace("§ 91000(c)", "§ 91011")
    t = t.replace("0.590-acre", "0.31-acre").replace("0.590 ac", "0.31 ac")
    t = t.replace("0.31-acre pond verified OFF-STREAM (430.2 ft from nearest mapped stream)", "0.31-acre pond (County Water_Bodies polygon 166586) verified OFF-STREAM (440 ft from nearest mapped stream)")
    t = t.replace("pond 430 ft off-stream", "0.31-acre pond (County Water_Bodies polygon 166586) 440 ft off-stream")
    t = t.replace("Pedroza's Dec. 4, 2018 Williamson Act motion", "Pedroza's Dec. 18, 2018 Williamson Act vote (Item 9C; Dillon moved, Gregory seconded, Pedroza voted YES; continued from Dec. 4)")
    t = t.replace("following Pedroza's Dec. 4, 2018 Williamson Act motion benefiting Read.", "following the Dec. 18, 2018 Williamson Act vote on Read's parcels (Item 9C; Dillon moved, Gregory seconded, Pedroza voted YES; continued from Dec. 4).")
    t = t.replace("3149 " + "Vichy" + " Ave (049-250-009): vines and buildings all built after 2014 in the groundwater-short area;",
                  "APN 049-250-009: vines and buildings all built after 2014 in the groundwater-short area; the Pedrozas bought on Dec 19, 2024, so only the post-purchase planting (over 0.25 ac) is theirs;")
    t = t.replace("3149 " + "Vichy" + " Ave (049-250-009), Pedroza / Vinedos AP. No vines and no center-north building from 2002 to 2014; both appear by 2018–2021; more vines planted after December 2024;",
                  "APN 049-250-009, Pedroza / Vinedos AP. No vines and no center-north building from 2002 to 2014; both appear by 2018–2021, before the Pedrozas bought on Dec 19, 2024; only the planting after that purchase (over 0.25 ac) is attributed to the Pedrozas;")
    t = t.replace("Llamas parcel 049-242-001: 2.683 acres of vineyard sit outside every erosion control plan, and the parcel has no plan at all.",
                  "Llamas parcel 049-242-001 (3162 Vichy Ave): live GIS shows 3.373 acres of vineyard outside replant erosion control plan P21-00241 (approved Oct 13, 2021; blocks B and C, 2.6 ac), out of 5.989 vine acres. Earlier Muse figure: 2.683 ac.")
    t = t.replace("• Permit-hold rules (NCC § 15.08.040) can freeze work on the 87.97 unplanted vineyard acres still\nallowed under P06-01508 on Vinedos AP parcels.",
                  "• Permit-hold rules (NCC § 15.08.040(E)) let the County hold permits that affect the violating portion of the\nland. They are not an automatic freeze on all 87.97 unplanted vineyard acres still allowed under P06-01508.")
    t = t.replace("• La Fe: a permit hold on 87.97 unplanted acres,", "• La Fe: a permit hold on permits affecting the violating portion (NCC § 15.08.040(E); not an automatic freeze on all 87.97 unplanted acres),")
    t = t.replace("032-160-089 4110 Atlas Peak</td><td>Vinedos AP</td><td>A (water)</td><td>Region 5 non-member; 0.73 acres outside the erosion control plan;",
                  "032-160-089 4110 Atlas Peak</td><td>Vinedos AP</td><td>A (water)</td><td>Land case (vines planted by 2014; Vinedos owned it only Apr 18 – Oct 9, 2025): Region 5 non-member; 0.73 acres outside the erosion control plan;")
    t = t.replace("Pearls 2025 fungicides on Circle R site 7E-2,", "Pearls (Op-ID 2800140) 2025 fungicides on Circle R Site ID 7E-2,")
    t = t.replace("On 7E-2 (4300 Atlas Peak Rd), planted acres jumped", "On Site ID 7E-2 (Op-ID 2800501, 4300 Atlas Peak Rd), planted acres jumped")
    t = t.replace("Certified copy of 2025-0015191 and City PL25-0100 file needed to confirm Pedroza's\nexact post-LLA ownership share.",
                  "Deed chain checked: the buyer is Napa Community Real Estate Fund, LP; no Pedroza link.")
    return t

def fix_oldsonoma_body(t):
    t = t.replace("2344 Old Sonoma Road (004-291-024). This parcel was created by City lot line adjustment PL25-0100\nand bought by the Pedroza side by Deed 2025-0015191. The City should check that the lot line conditions\nwere met.", "")
    t = t.replace("• 2344 Old Sonoma Road (004-291-024), bought by Deed 2025-0015191 after Pedroza left office.\nCheck whether any loan or deal tied to it started while he was still in office.", "")
    return t

def fixlists(t):
    out = []
    prev_list = False
    for ln in t.split("\n"):
        m = re.match(r"^(\s*)([-*+]|\d+\.)\s+(.*)$", ln)
        if m:
            ind = len(m.group(1))
            lvl = 0 if ind < 2 else (1 if ind < 6 else 2)
            if not prev_list and out and out[-1].strip():
                out.append("")
            out.append("    " * lvl + "- " + m.group(3))
            prev_list = True
        else:
            if prev_list and ln.strip() and not ln.startswith(" "):
                out.append("")
            out.append(ln)
            if ln.strip():
                prev_list = False
    return "\n".join(out)

def fixsep(t):
    L = t.split("\n")
    for i in range(1, len(L)):
        if re.match(r"^\|\s*:?-+:?\s*\|", L[i]) and L[i-1].startswith("|"):
            h = L[i-1].count("|"); sN = L[i].count("|")
            if sN == h + 1:
                L[i] = re.sub(r"^\|\s*:?-+:?\s*\|", "|", L[i], count=1)
    return "\n".join(L)



def fixes2(t):
    t = fixes(t)
    t = t.replace("- Permit-hold rules (NCC § 15.08.040) can freeze work on the **87.97 unplanted vineyard acres** still allowed under P06-01508 on Vinedos AP parcels. That locks up millions of dollars of Napa vineyard value.",
                  "- Permit-hold rules (NCC § 15.08.040(E)) let the County hold permits that affect the violating portion of the land. They are not an automatic freeze on all **87.97 unplanted vineyard acres** still allowed under P06-01508.")
    t = t.replace("- **La Fe:** a permit hold on 87.97 unplanted acres,", "- **La Fe:** a permit hold on permits affecting the violating portion (NCC § 15.08.040(E); not an automatic freeze on all 87.97 unplanted acres),")
    t = t.replace("- **Vinedresser (#2800810)** reported 8.05 treated acres on 1.21 planted acres at Ranch 155.\n", "")
    t = t.replace("**2344 Old Sonoma Road (004-291-024).** This parcel was created by City lot line adjustment PL25-0100 and bought by the Pedroza side by Deed 2025-0015191. The City should check that the lot line conditions were met.\n", "")
    t = t.replace("3. **2344 Old Sonoma Road (004-291-024)**, bought by Deed 2025-0015191 after Pedroza left office. Check whether any loan or deal tied to it started while he was still in office.\n", "")
    t = t.replace("| 004-291-024 | 2344 Old Sonoma Rd | Pedroza unit | B | Lot line adjustment PL25-0100 compliance | Deed 2025-0015191 |\n", "")
    t = t.replace("| 05_CityOfNapa_CodeEnforcement_Total_Complaint | City of Napa Code Enforcement | 1207 Coombs, 1827 Clay, 2344 Old Sonoma |", "| 05_CityOfNapa_CodeEnforcement_Total_Complaint | City of Napa Code Enforcement | 1207 Coombs, 1827 Clay |")
    t = t.replace(" *(separate City code issue at " + chr(96) + "1207 Coombs St" + chr(96) + " & " + chr(96) + "2344 Old Sonoma Rd" + chr(96) + " covered in Filing 05)*", " *(separate City code issue at " + chr(96) + "1207 Coombs St" + chr(96) + " covered in Filing 05)*")
    t = t.replace("Lead / Grade B, pending the docket PDF.</td><td>NROWS / NRWS / NVWMA</td><td>A</td>", "Lead / Grade B, pending the docket PDF.</td><td>NROWS / NRWS / NVWMA</td><td>B (Lead)</td>")
    t = t.replace("Pearls: U.S. Labor Department found 26 farm-labor violations, $8,198 back wages to 19 workers, $36,000 penalty (closed Aug 2018).",
                  "Pearls: U.S. Labor Department Case 1861047 (one single case, Lodi, closed Aug 9, 2018) found 26 farm-labor violations: $36,000 penalty + $8,198 back wages to 19 workers = $44,198.")
    t = t.replace("Clover Flat: DA settlement about $6.7M restoration + $100K penalty (Napa Superior 25CV001855, Sept 2025);",
                  "Clover Flat: DA settlement about $6.6M restoration + $100,000 civil penalty (about $6.7M total) (Napa Superior 25CV001855, Sept 2025);")
    t = t.replace("settled with the District Attorney for about $6.7 million in restoration plus a $100,000 penalty",
                  "settled with the District Attorney for about $6.6 million in restoration plus a $100,000 civil penalty (about $6.7 million total)")
    t = t.replace("<tr><td>2344 Old Sonoma Rd: Pedroza sat in 6 closed-session meetings (Jul–Oct 2021) on the County's sale of this property; in 2025 it was bought by Napa Valle LLC (2025-0015191).</td><td>Pedroza / Napa Valle LLC</td><td>B</td><td>Gov. Code § 1090 — needs the full deed chain</td><td>BOS minutes; deed</td><td>3.3</td></tr>\n", "")
    t = t.replace("Heritage farm labor contractor license FLC000184249 expired Dec 17, 2026, while Heritage managed and sprayed the Vinedos vineyards through 2025 and 2026.</td><td>Heritage / Vinedos AP</td><td>A</td>",
                  "Heritage farm labor contractor license FLC000184249 expired Dec 17, 2026, while Heritage managed and sprayed the Vinedos vineyards through 2025 and 2026. Held at Grade B: only one day past expiry, and the County registration runs to Dec 31, 2026.</td><td>Heritage / Vinedos AP</td><td>B</td>")
    return t


def drop_lines(t, name):
    L = t.split("\n")
    out = []
    i = 0
    while i < len(L):
        ln = L[i]
        if name == "E3":
            if "Net-New Real Estate Lead — 2344 Old Sonoma Road" in ln:
                i += 1
                while i < len(L) and L[i].startswith("   ") and L[i].strip():
                    i += 1
                continue
            if ln.startswith("- **2344 Old Sonoma Road (Grade B Lead"):
                i += 1
                continue
        if name == "E6":
            import re as _re
            ln = _re.sub(r"^(\s*)- (\*\*)?#", r"\1- \2No. ", ln)
            if "Ranch 155" in ln and ln.startswith("|"):
                i += 1
                continue
            ln = ln.replace('the Vinedresser Ranch 155 "8.05 on 1.21" report was rejected by the county, and ', '')
            ln = ln.replace("- **Two earlier claims do not hold as stated:** Heritage", "- **One earlier claim does not hold as stated:** Heritage")
        out.append(ln)
        i += 1
    return "\n".join(out)

def e7_trim(t):
    # replace section 1 (Old Sonoma 1090 audit) with a one-paragraph drop note
    a = t.find("## 1. ")
    b = t.find("## 2. ")
    if a != -1 and b != -1:
        t = t[:a] + "## 1. 2344 Old Sonoma Road (APNs 004-291-015 / 004-291-024) — claim dropped\n\nThe earlier Gov. Code § 1090 lead on 2344 Old Sonoma Road is **dropped**. Napa Valle, LLC (#202252618849) was dissolved on December 19, 2024, more than 10 months before Deed 2025-0015191 (October 30, 2025). The buyer is Napa Community Real Estate Fund, LP (#202116000013, general partner NAPA HHS GENPAR LLC, agent Charles E. Loveman Jr. of Heritage Housing Partners). No Form 700, donor or company link ties Pedroza to the buyer. No § 1090 claim is made on this property.\n\n---\n\n" + t[b:]
    t = t.replace("# E7: 2344 Old Sonoma Rd (§ 1090 Red-Team Audit), Clover Flat", "# E7: 2344 Old Sonoma Rd Deed Check (Claim Dropped), Clover Flat")
    t = t.replace("(1) the " + chr(96) + "2344 Old Sonoma Rd" + chr(96) + " (" + chr(96) + "004-291-015" + chr(96) + " → " + chr(96) + "004-291-024" + chr(96) + ") " + chr(96) + "Gov. Code § 1090" + chr(96) + " lead", "(1) the deed check on 2344 Old Sonoma Rd (004-291-015 → 004-291-024), which dropped the earlier lead")
    t = t.replace("1. **" + chr(96) + "2344 Old Sonoma Rd" + chr(96) + " — Grade-A Red-Team Correction (Drop " + chr(96) + "§ 1090" + chr(96) + " Claim Unless Certified Deed Shows Otherwise):**", "1. **2344 Old Sonoma Rd — earlier § 1090 lead dropped:**")
    return t


def filing_fixes(t, name):
    t = fixes2(base_clean(t))
    # 01A
    t = t.replace("Confirm case number for the December 14, 2026 Vichy Avenue complaint (APN 049-250-009).", "Confirm case number for the December 14, 2026 complaint on APN 049-250-009.")
    t = t.replace("Atlas Peak / Vichy — CE26-00291 APN Correction, 3149 " + "Vichy" + " MST Intake", "Atlas Peak / APN 049-250-009 — CE26-00291 APN Correction, APN 049-250-009 MST Intake")
    # 01B
    t = t.replace("**Hold all further earthmoving, clearing, fencing, and planting** across the approximately **87.97 unplanted vineyard acres** remaining under P06-01508 on Vinedos AP LLC's parcels (NCC § 15.08.040 permit hold; NCC § 18.108.140(B))",
                  "**Hold further permits that affect the violating portions** of Vinedos AP LLC's parcels under P06-01508 (NCC § 15.08.040(E) holds permits affecting the violating portion; it is not an automatic freeze on all 87.97 unplanted vineyard acres remaining under P06-01508; NCC § 18.108.140(B))")
    t = t.replace("Count 7: 4110 Atlas Peak Road (APN 032-160-089, Vinedos AP LLC) — Pre-2014 Vines Outside", "Count 7 (land case, not a Pedroza case): 4110 Atlas Peak Road (APN 032-160-089, Vinedos AP LLC) — Pre-2014 Vines Outside")
    t = t.replace("December 14, 2026 Atlas Peak and Vichy Avenue code compliance filings", "December 14, 2026 Atlas Peak and APN 049-250-009 code compliance filings")
    # Vichy count 3 attribution
    t = t.replace("Count 3: 3149 " + "Vichy" + " Avenue (APN 049-250-009, Vinedos AP LLC / Alfredo & Brenda Pedroza)", "Count 3: APN 049-250-009 (Vinedos AP LLC / Alfredo & Brenda Pedroza)")
    t = t.replace("followed by further post-December 12, 2024 deer-fenced, drip-irrigated\nvineyard planting (>0.25 ac) after Alfredo and Brenda Pedroza purchased the parcel on December\n19, 2024",
                  "followed by further post-December 12, 2024 deer-fenced, drip-irrigated\nvineyard planting (>0.25 ac) after Alfredo and Brenda Pedroza purchased the parcel on December\n19, 2024. The 2018–2021 vines and structures predate that purchase; only the post-purchase planting (>0.25 ac) is attributed to the Pedrozas")
    # 02
    t = t.replace(" and **8.05 treated ac on 1.21 planted ac** on 11E-1 RANCH 155 (665%, 2026-03-27, doc 16689471).", ".")
    t = t.replace("Unregistered Vineyard at 3149 " + "Vichy" + " Ave", "Unregistered Vineyard at APN 049-250-009")
    t = t.replace("Pearls Farm Labor Inc. (#2800140, Site 7E-2)", "Pearls Farm Labor Inc. (Op-ID #2800140, Site ID 7E-2)")
    t = t.replace("### B. Pearls Farm Labor Inc. (#2800140, 1827 Clay St) — Unavoidable Dilemma on Five 2025 Fungicides (Site 7E-2, APN 032-550-022)",
                  "### B. Pearls Farm Labor Inc. (Op-ID #2800140, 1827 Clay St) — Unavoidable Dilemma on Five 2025 Fungicides (Op-ID 2800140, Site ID 7E-2, APN 032-550-022)")
    t = t.replace("Site 7E-2 (\"LA FE VINEYARD\")", "Site ID 7E-2, Op-ID 2800650 (\"LA FE VINEYARD\")")
    t = t.replace("also reported under Site 7E-2 (\"LA FE VINEYARD\")", "also reported under Site ID 7E-2, Op-ID 2800650 (\"LA FE VINEYARD\")")
    # 04
    t = t.replace("Also verify whether the post-office acquisition of **APN 004-291-024** (2344 Old Sonoma Rd, LLA PL25-0100, Deed **2025-0015191**) involved pre-departure loans or counterparties.", "")
    t = t.replace(" & 1207 Coombs St / 2344 Old Sonoma Rd Audit", " & 1207 Coombs St Audit")
    # 05
    t = t.replace(", and LLA PL25-0100 Audit at 2344 Old Sonoma Rd (004-291-024)", "")
    if name.startswith("05_"):
        a = t.find("3. **2344 Old Sonoma Road (APN 004-291-024)**")
        if a != -1:
            b = t.find("\n", a)
            t = t[:a] + t[b+1:]
        a = t.find("## Property 3: 2344 Old Sonoma Road")
        if a != -1:
            b = t.find("\n## ", a + 5)
            t = t[:a] + (t[b+1:] if b != -1 else "")
    # 09
    t = t.replace(", 1827 Clay St, and 2344 Old Sonoma Rd", ", and 1827 Clay St")
    t = t.replace("- **2344 Old Sonoma Rd** (APNs 004-291-024 and 004-291-015)\n", "")
    t = t.replace("(Atlas Peak, 3149 " + "Vichy" + " Ave, 2110 Penny Ln & 1190 Bayview Ave)", "(Atlas Peak, APN 049-250-009, 2110 Penny Ln & 1190 Bayview Ave)")
    t = t.replace("Pearls Farm Labor Inc. (#2800140, Site 7E-2)", "Pearls Farm Labor Inc. (Op-ID #2800140, Site ID 7E-2)")
    t = family(t)
    return t


def filing_post(t):
    t = t.replace("APN 049-250-009 (049-250-009)", "APN 049-250-009")
    t = t.replace("049-250-009 (APN 049-250-009)", "049-250-009")
    t = t.replace("**APN 049-250-009 (— ", "**APN 049-250-009 (")
    t = t.replace("(Deed 2024-0018642; transferred to Vinedos AP LLC October 15, 2025, Deed 2025-0014380).",
                  "(Deed 2024-0018642; transferred to Vinedos AP LLC October 15, 2025, Deed 2025-0014380). **Attribution:** the 2018–2021 vines and structures predate the Pedrozas' December 19, 2024 purchase; only the post-purchase planting (>0.25 ac) is attributed to the Pedrozas.")
    t = t.replace('Site 7E-2 ("LA FE VINEYARD")', 'Site ID 7E-2 under Op-ID 2800650 ("LA FE VINEYARD")')
    t = t.replace('Site 7E-2 ("CIRCLE R")', 'Site ID 7E-2 under Op-ID 2800140 ("CIRCLE R")')
    return t


def fixes3(t):
    t = fixes2(t)
    t = t.replace(", and on 11E-1 RANCH 155 sprayed 8.05\ntreated ac on 1.21 planted ac (665%, 2026-03-27, doc=16689471).", ".")
    t = t.replace(", and on 11E-1 RANCH 155 sprayed 8.05 treated ac on 1.21 planted ac (665%, 2026-03-27, doc=16689471).", ".")
    # corrections list: do not repeat dropped wording
    t = t.replace("not 0.590 ac.", "replacing the earlier federal NHD figure.")
    t = t.replace(', never "no plan at all".', ".")
    t = t.replace('the Vinedresser Ranch 155 "8.05 on 1.21" report (County marked it rejected)', "the Vinedresser Ranch 155 over-treatment report (the County marked both rows rejected)")
    t = t.replace("the E.D.\nCal. CSPA v. Northern Recycling &amp; Waste Services case (a 2014 Paradise, CA facility, not Napa)", "the 2014 Eastern District federal Clean Water Act case against a Paradise, CA facility that is not Napa NRWS")
    t = t.replace("the E.D. Cal. CSPA v. Northern Recycling &amp; Waste Services case (a 2014 Paradise, CA facility, not Napa)", "the 2014 Eastern District federal Clean Water Act case against a Paradise, CA facility that is not Napa NRWS")
    t = t.replace("The earlier 0.590 ac figure came from the federal NHD layer and is replaced.", "The earlier figure came from the federal NHD layer and is replaced.")
    return t


def fixes4(t):
    t = fixes3(t)
    t = t.replace(" and reported 8.05 treated ac on 1.21 planted ac at Ranch 155 (2026-03-27, doc=16689471).", ".")
    t = t.replace(", and on 11E-1 RANCH 155 sprayed **8.05 treated ac on 1.21 planted ac** (665%, 2026-03-27, doc=16689471).", ".")
    return t


_prev4 = fixes4
def fixes4(t):
    t = _prev4(t)
    t = t.replace(' Per guardrail, no § 1695.7 grower liability is asserted on 3162 Vichy Ave.', '')
    t = t.replace(' Per guardrail, **no `§ 1695.7` grower liability** is asserted on `3162 Vichy Ave`.', '')
    return t


_prev4b = fixes4
def fixes4(t):
    t = _prev4b(t)
    t = t.replace(' Listed only, per the guardrail.', ' Listed only.')
    t = t.replace('the Vinedresser Ranch 155 over-treatment report', 'the rejected Vinedresser over-treatment report at site 11E-1')
    return t


_prev5 = fixes4
def fixes4(t):
    t = _prev5(t)
    t = t.replace("Certified copy of `2025-0015191` and City `PL25-0100` file needed to confirm Pedroza's exact post-LLA ownership share.", "Deed chain checked: the buyer is Napa Community Real Estate Fund, LP; no Pedroza link.")
    return t


def fixes_v3(t):
    t = fixes4(t)
    # E9
    t = t.replace("*(Note: Per Guardrail #5, APN `032-550-014` is explicitly excluded as a violation parcel — `CE26-00291` was a PBES clerical typo for `032-160-084`.)*",
                  "*(Note: APN `032-550-014` is not a violation parcel; `CE26-00291` was a PBES clerical typo for `032-160-084`.)*",
                  )
    t = t.replace("excluding cleared `032-550-014`", "excluding `032-550-014`, which was a PBES clerical typo for `032-160-084`")
    t = t.replace("an immediate **permit hold under `NCC § 15.08.040`** freezing **87.97 unplanted entitled vineyard acres** across Vinedos AP's Atlas Peak parcels.",
                  "a **permit hold under `NCC § 15.08.040(E)`** on further permits that affect the violating portions of Vinedos AP's Atlas Peak parcels (not an automatic freeze on the 87.97 unplanted entitled acres).")
    t = t.replace("(Both HIGH-HAZARD DSOD Dams on Milliken Creek)", "(Both listed HIGH hazard in the federal dam inventory)")
    # E10: drop the internal guardrail block
    a = t.find("## Hard Guardrails Enforced")
    if a != -1:
        b = t.find("## Executive Verdict", a)
        if b != -1:
            t = t[:a] + t[b:]
    t = t.replace("5. **Disproven claim dropped cleanly:** `2344 Old Sonoma Rd` `Gov. Code § 1090` claim dropped cleanly", "")
    # E11: drop internal guardrail block
    a = t.find("**Hard Guardrails Verified:**")
    if a != -1:
        b = t.find("## Executive Summary", a)
        if b != -1:
            t = t[:a] + t[b:]
    return t


_prev_v3 = fixes_v3
def fixes_v3(t):
    t = _prev_v3(t)
    t = t.replace("Counsel admitted to FPPC Enforcement (Feb. 25, 2022) that Pedroza served as loan guarantor",
                  "A Feb. 25, 2022 counsel statement to FPPC Enforcement (Lead / unverified; the letter is not held on disk) reportedly said Pedroza served as loan guarantor")
    t = t.replace("Visit Napa Valley County contracts total $57,784,970.77.",
                  "Visit Napa Valley County contracts: verified total $55,847,552.77 (FY22–FY27); the $57,784,970.77 grand total is an unreconciled Lead ($1,937,418 gap).")
    t = t.replace("(plus $1,937,418 in FY16–FY21 = $57,784,970.77 total)",
                  "(plus $1,937,418 in FY16–FY21 = $57,784,970.77 grand total, an unreconciled Lead)")
    t = t.replace("| **Grand Total VNV County Contracts** |", "| **Grand Total VNV County Contracts (unreconciled Lead)** |")
    return t
