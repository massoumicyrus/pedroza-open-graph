# FLEET ORDERS v2 — NETWORK LAND, CODE & REGULATORY AUDIT (CANONICAL)
Version: 2026-12-18 v2 (supersedes Claude's v1; merges v1 + live baseline at commit \`e1016245\` + Claude's Dec 14 PBES red-team audit) · Owner: Cyrus · Applies to: Muse fleet, Grok, Claude

## 0. MISSION
Audit every parcel held or operated by every member of the Pedroza network for code, land-use, water, pesticide, alcohol, labor and enforcement-history violations. Rank findings by damage to the land: vines removed, entitlements frozen, irrigation stopped. Second goal: prove that the County did not enforce while Pedroza held office (the "immunity record").

Scope is TOTAL. Every APN, every entity, every year that records exist. Do not narrow scope. Do not stop at the first violation on a parcel.

**Canonical baseline to pull first (audit and expand; do not redo):**
- Repo: \`massoumicyrus/pedroza-open-graph\`, branch \`handoff/2026-12-18-canonical-code-and-parcel-inventory\`, HEAD \`e1016245\`
- Directory: \`inventory/code_and_parcel_2026-12-18/\`
  - \`CANONICAL_CODE_AND_PARCEL_INVENTORY.{json,md}\` (29-parcel seed + legal framework)
  - \`DEEP_PARCEL_VIOLATIONS_2026-12-18.md\` + \`deep_parcel_violations.json\` (37 active parcels: GIS, wells, DWR OSWCR, eWRIMS, USGS 3DEP slopes, City Title 17 zoning, Assessor, 2015 vs 2026 aerials)
  - \`DEEP_ENTITY_AND_REGULATORY_VIOLATIONS_2026-12-18.md\` + \`deep_entity_violations.json\` (252,204-row PUR audit, ABC/TTB, DOL H-2A, 2025 Leaving Office Form 700s, CAL-ACCESS lobbyist firm 1334301)
  - \`AGENCY_COMPLAINTS_2026-12-18.md\` + \`AGENCY_COMPLAINTS_ADDENDUM_2026-12-18.md\`

**Output destinations.** Repo: \`inventory/network-audit/\` on a dated handoff branch. If a session is writing to Google Sheets instead, use the same file names as tab names (\`roster\`, \`parcels\`, \`S1_pedroza\`, ... \`NETWORK_AUDIT_RANKED\`) and the column schema in Section 8, and mirror the tabs back to the repo branch.

## 1. STANDING RULES (NON-NEGOTIABLE)
1. Canonical source of truth: GitHub \`massoumicyrus/pedroza-open-graph\` (+ \`object-graph-public\`). Write outputs under \`inventory/network-audit/\`. Work on a dated handoff branch (\`handoff/YYYY-MM-DD-<session>\`) and open a PR. Never commit to main.
2. Never file, email, submit, post or send anything without Cyrus's explicit approval.
3. Never include Cyrus's mailing address or any family home street address. Cite APNs only. Never cite Cyrus as a source in anything agency-facing.
4. **Esteban Llamas / 3162 Vichy guardrail:** Do NOT build or trigger Labor Code § 1695.7 grower joint-liability claims that touch 3162 Vichy (this could hit Cyrus's late mother's estate). Scope all FLC/labor enforcement strictly to Pedroza, Read, Mori, Flores, Heritage, Dominguez and Pearls parcels and operators.
5. **Known false positive (drop it):** \`Vinedos Distribution, LLC\` (CA SOS 202111610249; ABC 00670515 / prior 00626960; Windsor/Santa Rosa) is an unrelated Ohio LLC. Do not attribute it to Pedroza. Also hold \`A&W Capital Ventures LLC\` (CA SOS 202252013551) until the "Alfredo Pedroza from San Francisco" identity is confirmed.
6. Primary records only: Napa County GIS layers, Assessor roll, Recorder document numbers, PBES/ECP permit numbers, CalAgPermits/PUR records (CPRA #26-1808, #26-2025, #26-2138 and later), Water Board records, eWRIMS, CA SOS bizfile, DIR FLC registry, ABC LicenseQuery, FPPC/NetFile, Board agendas/minutes, aerial imagery with capture date. Every fact carries its document ID or layer name and the date it was pulled.
7. A missing record is a finding (state "no record found in <source> as of <date>"). It is not proof of absence.
8. Ledger rule: collapse each person's entities into ONE counterparty. Pedroza + spouse + family + in-laws (incl. Ricardo Dominguez and Janet Llamas) = ONE unit. Record every flow between counterparties (land, money, easements, labor, addresses, permits, votes) in both directions.
9. Innocent-explanation test: every finding must include (a) the innocent explanation the target would give; (b) the record that defeats it or would defeat it. Grade A = primary record in hand and innocent explanation defeated. B = primary record in hand, defeating record identified but not yet held. C = indicator only (a finding with no (b) is C).
10. Land-impact tiers: L1 entitlement freeze/loss (permit hold, ECP denial, future planting blocked; e.g. 87.97 unplanted acres, roughly $9M–$22M) · L2 vine removal (setback, unpermitted block, clearing) · L3 irrigation/water cut (groundwater, well, unpermitted pond) · L4 penalties on operators/owners (ABC, H-2A, FLC, PUR, Form 700) · L5 paperwork/enrollment.
11. **Institutional ally:** City of Napa Utilities owns Milliken Reservoir. Atlas Peak network parcels drain into it. A drinking-water utility has its own standing and motive to act.
12. No narrative padding. Tables and rows.

## 2. COUNTERPARTY ROSTER (seed; S0 must complete it)
| Unit | Known people | Known entities (verify all via SOS) |
|---|---|---|
| PEDROZA | Alfredo Pedroza, Brenda Pedroza, Ricardo Dominguez (brother-in-law), Janet Llamas, other in-laws | Vinedos AP LLC, Napa Valle LLC, AP Advisors LLC, 1200 Jefferson St LLC, 1207 Coombs St LLC, Provecho Wine Company LLC, Dominguez Family Vineyards |
| READ | Peter Read | Circle R Ranch LLC, Rocking R Ranch LLC, Foss Valley Ranch LLC |
| MORI | Brandt Mori (+ Grant Long, Ryan Pickett, Ryan Stiefvater on White Rabbit) | 4300 Atlas Peak, LLC; White Rabbit Investments, LLC; all entities at 952 School St #101; Gandona, Inc. (seller of 4300 Atlas Peak) as linked counterparty |
| FLORES | Leodegario Flores Martinez, Guadalupe Flores Martinez | Pearls Farm Labor Inc., Blessed Futures LLC, Thriving Vineyards LLC, Flores Family Estates (Op ID 2800599), Artisan Cooperages Inc. |
| LLAMAS | Esteban Llamas | all Llamas entities; verify Vinedos AP LLC manager role (see guardrail 1.4) |
| MURRAY | Michael Murray | Local People; NRWS-linked entities |
| OPERATORS | — | Heritage Vineyard Mgmt Inc., Bianco Winegrowing, T & M Agricultural Services LLC, Vinedresser, Big Ranch Vineyards Inc., Grand Crew |

Any new person/entity found sharing an officer, agent, address, parcel, easement, lease, loan or Operator ID site with a unit above is added to the roster and the unit's session.

## 3. VERIFIED BASELINE IN HAND (seed for audit; from e1016245)

### 3.1 Parcels — 37 active
**29 canonical:** 002-153-009 (1827 Clay St) · 003-133-009 (1207 Coombs St) · 003-152-027 (1200 Jefferson St) · 004-291-024 (2344 Old Sonoma Rd) · 007-352-009 (2433 Flagstone Dr) · 032-120-027 (4310 Atlas Peak Rd) · 032-120-032 (4300 Atlas Peak Rd) · 032-160-072, -084 (La Fe), -085, -086, -087, -088, -089 (4110 Atlas Peak Rd) · 032-550-013, -014, -015, -016, -017, -020, -021, -022 (3683 Atlas Peak Rd), -023 (3681 Atlas Peak Rd), -024 (3675 Atlas Peak Rd), -025 · 038-355-003 (3665 Parrett Ave) · 038-451-022 (1925 Trinity Way) · 049-010-037 (2119 Monticello Rd) · 049-250-009 (3149 Vichy Ave).

**8 newly discovered:** 061-151-008 (Alfredo & Brenda Pedroza) · 061-161-011 (Alfredo & Brenda Pedroza, 2023–2025) · 007-065-005 (Janet Llamas / Ricardo Dominguez) · 058-602-047 (Blessed Futures LLC) · 046-351-011, 047-280-022, 035-480-007, 035-480-008 (Thriving Vineyards LLC / Flores Martinez).
Resolved: 3681 Atlas Peak Rd (Dominguez's expired FLC address) = Read's 032-550-023. Retired 032-120-015 → Mori's 032-120-032 via LLA 2110 (2025-0005408); carries expired tank permit BC22-02116 and ~0.09–0.10 ac of Block 3 (P15-00259 / P25-00313) mapping onto Land Trust of Napa County parcel 032-480-028.

### 3.2 Slope-verified stream setbacks (L2)
- Mori 032-120-032: vines 54.0–56.3 ft from mapped stream on 28.2% slope; 65-ft setback required (NCC § 18.108.025(B)(1)) → 9–11 ft encroachment; 100% of 12.114 ac vines on mapped landslide; 0.692 ac outside ECP; P25-00313 still "Ready to Issue" after July 2025 clearing.
- Read 032-550-013: vines 46.6–47.1 ft from stream on 14.4% slope; 55-ft setback required → ~8 ft encroachment; 21.926 of 25.937 ac vines outside any ECP (verify 2002/2005 fallow status).
- Flores 046-351-011: vines at 0.0 ft from Kreuse Creek (13.1–13.3 ft from mapped stream, 1.5% slope, 45-ft required); 1.129 of 3.502 ac outside ECP.
- Vichy 049-250-009: Sarco Creek intersects the parcel at 0.0 ft; Accela E25-00054 carried 3 STRM-02 stream conditions (Feb 14, 2025).
- Seed still open: 032-550-022 (70.6 ft).

### 3.3 Ponds, wells, groundwater (L3)
- Mori 032-120-032: 0.590-ac NHD pond, zero eWRIMS right or Statement.
- Read 032-550-022: 0.553-ac pond; S022157 Inactive; L032118 (2.0 AF) is Livestock Registration only. Only well WCR2020-016866 is Domestic-only despite 7.203 ac vines.
- Read 032-550-015: 0.148-ac pond, zero eWRIMS filing.
- Read 032-550-024: 29.107 ac vines; only well WCR2022-009720 Domestic-only.
- Read 032-550-025: Williamson Act non-prime contract on 25.30 ac, 0.00 ac vines, below 40-ac minimum (Gov. Code § 51222).
- La Fe 032-160-084: 16.414 ac vines, zero wells on parcel; 400-gpm irrigation well WCR2006-005838 sits on unplanted 032-160-085 (off-parcel export / P06-01508 Condition 6); $0 GrowingImproved on tax roll.
- Vichy 049-250-009: 100% MST, Domestic-only well WCR0098379, post-2015 vineyard on former pasture; Assessor 1 bldg / 872 sq ft vs GIS 3 bldgs / 5,875 sq ft (+5,003 sq ft unassessed) + pool.
- Monticello 049-010-037: 61.5% MST; 2.718 ac vines, 0.0 under ECP; only well WCR1999-005447 Domestic-only; GIS 523 sq ft structure, Assessor BuildingCount none. Pedroza owned Jan 2024 – Jun 20, 2025.
- Flores 046-351-011: 100% MST, Domestic-only well WCR1999-005791; GIS 5,301 sq ft vs Assessor 3,049 sq ft.
- Flores 047-280-022: 4.501 of 7.675 ac outside ECP; two Domestic-only wells (WCR2002-003685/-003686); eWRIMS A029742 4.4 AF on 0.575-ac pond; GIS 4 bldgs 3,416 sq ft vs Assessor 1 bldg 1,560 sq ft.
- Mori 032-120-027: 0.771 ac outside P05-0103, 100% landslide; GIS 4,062 sq ft vs Assessor 2,820 sq ft.

### 3.4 City zoning, ABC/TTB (L4)
- 1827 Clay St (002-153-009) zoned RT 5: commercial/business/administrative offices not permitted (NMC Ch. 17.08); Pearls Farm Labor HQ in Suite 100 (lease 2022-0022802); Artisan Cooperages lease 2022-0022804; Flores Family Estates Op ID 2800599 registered there; open case FCE0808-0017.
- 1207 Coombs St (003-133-009) zoned DN: wine tasting needs Use Permit (C*), ground floor only, pre-May 1, 2012 nonresidential buildings only (NMC Ch. 17.10 Table 17.10-2); zero Use Permit on EnerGov; residential reroof ROOF-2611-0022, final inspection requested Dec 21, 2026. Two ABC licenses reported: Bonita Bonita #657230 (1st floor) and 63 Raw Acres #680274 (2nd floor).
- Provecho Wine Company LLC (formed Jan 21, 2025, 1207 Coombs St): no ABC license held by Provecho, Vinedos AP LLC or Alfredo Pedroza, while provechowines.com offers 2023 Provecho Cabernet Sauvignon at $95/bottle DTC (Bus. & Prof. Code §§ 23300, 23355, 25617; 27 U.S.C. §§ 203, 205(e)).
- White Rabbit Investments LLC: ABC Type 02 #00664748 at 201 Devlin Rd only.

### 3.5 PURs, labor, political law (L4)
- 1,543 late PUR submissions (3 CCR § 6627): Bianco 2800475 743 (up to 115 days) · Grand Crew 2800232 678 (up to 128) · T & M 2800501 46 (up to 187) · Pearls 2800140 36 (up to 150) · Flores Family Estates 2800599 22 · Vinedresser 2800810 16 · Vinedos AP 2800650 2.
- Bianco Circle R 7E-1 planted acres jumped 45.0 → 75.0 (+30.00, Jan 12, 2026) vs 44.44 GIS ac; 38+ Bianco PURs with treated > planted (e.g. Kelham 12.08 vs 6.14).
- Vinedresser 11E-1: 8.05 treated on 1.21 planted. Gandona 2800945: 10 "Violation Permit = Yes" PURs Mar–May 2025.
- T & M: 2027 Op IDs on both Mori parcels; 7E-2 up +11.24 ac (13.3 → 24.54).
- Heritage Vineyard Management: 37 certified FY2026 H-2A workers (128 positions FY2020–FY2026); FLC000184249 expired Dec 17, 2026 (20 CFR §§ 655.132(b)(3), 655.182). Dominguez FLC-LR-1001271740 expired Nov 22, 2026.
- 2025 Leaving Office Form 700s late (Gov. Code § 87204): 22 days and 59 days. Omissions: 1827 Clay disposal 12/19/2024 and tenants; 1200 Jefferson St LLC, 1207 Coombs St LLC, Napa Valle LLC; 3149 Vichy; 2119 Monticello tenant (Big Ranch Vineyards Inc.) despite OVER $100,000 gross rent.
- CAL-ACCESS: Alfredo Pedroza listed as registered in-house lobbyist for AP Advisors LLC (firm 1334301); Gov. Code § 87406.3 one-year window 01/06/2025–01/06/2026. Do not count the late-filing days as a headline; the omissions and the lobbying window are the substance.

## 4. RED-TEAM UPDATES FROM CLAUDE'S DEC 14 PBES COMPLAINT AUDIT (apply to S1, S2, S5, S7, X2, X6, X8)
1. **Deer fence = top immunity exhibit (X2/C17).** May 24, 2022: Vinedos's engineer offered the County "a more formal analysis." Planner Brian Bordona declined and approved by email May 31, 2022, with reasoning that uses "likely" three times. Five minutes later the engineer replied "We will proceed." This happened while Pedroza sat on the Board.
2. **Groundwater (Count 2) splits in two.** The monitoring schedule may legitimately have ended by 2021; do not lead with it. The rule that a hydrogeologist must review the data before each new phase did not expire. La Fe was a new phase and no review is on file. That is the part that can reach the permit.
3. **Birds (Count 1a): hold.** The permit names CDFW and the federal wildlife service, not the County, as reviewers of the nest survey. Absence from County files proves little. Needs a CDFW CPRA; if CDFW has nothing, the count is solid.
4. **Oak clearing (Count 1b): hold until read.** La Fe carried conservation easement 2018-0019072, amended by 2021-0013728 (recorded about April 2021 by document number, before the June 2021 clearing). Pull both. If they do not cover La Fe at 2:1, the count stands (~33 acres owed). If they do, the count dies. Do not call it "clear-cut first, paperwork later" until both are read.
5. **Read financed Pedroza's land (X6).** Doc 2021-0018503 is a seller carry-back deed of trust: Vinedos borrowed from Read's three companies to buy the land while Pedroza was a Supervisor and a Vinedos member. Pair with deed 2021-0018502.
6. **Pedroza was in Vinedos during the clearing.** Form 700 shows membership Jan 29 – Nov 1, 2021; clearing was June–September 2021. (Dates taken from complaint text and a garbled scan; confirm from the page image.)
7. **Pedroza's block runs on Read's permit and bond.** Vinedos withdrew its application to split from Read's permit (P21-00286; County asked for more info Nov 18, withdrawal requested Dec 2, confirmed Dec 3, 2021; whole holding stayed under P06-01508) rather than answer County questions. Its engineer told the County to bill Read's account and rely on security Read had posted.
8. **Vinedos application signature appears to read "E. Llamas" (2021).** Verify from the image. If confirmed, log it as a S5/X6 ledger link, subject to guardrail 1.4.
9. **The Form 700 in the exhibit was filed for the Napa-Vallejo Waste Management Authority.** Ties into the Murray waste angle (S7).
10. **Corrections:** La Fe (032-160-084) is about 1,300 ft from Milliken Creek, so it has no stream-setback problem. The landslide mapping covers the entire 032-160-089 lot, not just the ~half-acre of vines, and those vines were planted by 2014, before Pedroza owned the lot.
11. **Before Teresa Bledsoe leaves PBES (Dec 21, 2026):** add no new counts; ask that four items be pulled into the existing cases: the oak preservation documents; the cost and bond agreement between Vinedos and Read; the groundwater pre-phase reviews; the lot line adjustment file and code case CE17-00030. (Any message to PBES needs Cyrus's approval.)

## 5. SESSION MAP
Run S0 first. Then S1–S7 and X1–X8 in parallel. S8 runs last.

| ID | Session | Charter | Output file |
|---|---|---|---|
| S0 | Roster & parcel master | SOS bizfile Statements of Information (all years) for every entity in all 7 units; Assessor + Recorder for every APN held since 2010; CalAgPermits Op ID sites; shared addresses. Expand 37 parcels to every APN held since 2010. | \`roster.csv\`, \`parcels.csv\` |
| S1 | PEDROZA unit | C01–C17 on 032-160-072..-089, 049-250-009, 049-010-037, 003-133-009, 003-152-027, 004-291-024, 007-352-009, 038-451-022, 038-355-003, 061-151-008, 061-161-011, 007-065-005. Audit Vichy STRM-02 + 5,875 vs 872 sq ft; 2119 Monticello >$100k rent and use; 1207 Coombs leases, Bonita Bonita / 63 Raw Acres, Provecho DTC; Section 4 items 5–7. | \`S1_pedroza.csv\` |
| S2 | READ unit | C01–C17 on 032-550-013..-017, -020..-025 + any new Read LLC APNs. Audit 29.13 ac outside P06-01508, -013 setback, -022/-015 ponds, -024/-022 domestic wells, -025 Williamson Act, P06-01508 Condition 6 pre-phase review gap; Read carry-back 2021-0018503. | \`S2_read.csv\` |
| S3 | MORI unit | C01–C17 on 032-120-032, 032-120-027, retired 032-120-015, Land Trust overlap 032-480-028, every other 952 School St #101 / White Rabbit parcel. July 2025 clearing before P25-00313, 0.590-ac pond, setback, BC22-02116, Gandona PURs, T & M. | \`S3_mori.csv\` |
| S4 | FLORES unit | C01–C17 on 002-153-009, 046-351-011, 047-280-022, 035-480-007/-008, 058-602-047, plus Flores Family Estates 2800599 and Artisan Cooperages. | \`S4_flores.csv\` |
| S5 | LLAMAS unit | C01–C17 on Esteban Llamas parcels and entities; verify Vinedos AP LLC manager role and La Amistad / Stagecoach farming; verify "E. Llamas" signature. Strict guardrail 1.4. | \`S5_llamas.csv\` |
| S6 | OPERATORS unit | Sites operated, not owned: Heritage (H-2A + expired FLC), Bianco, T & M, Grand Crew, Vinedresser, Big Ranch, Pearls (FLC000214972), Dominguez (expired FLC). Workers' comp (WCIRB; uninsured = stop-work under Labor Code § 3710.1), Cal/OSHA, WHD. | \`S6_operators.csv\` |
| S7 | MURRAY unit | Missing from prior packets; build from scratch. S0 + C01–C17 on Michael Murray, Local People, NRWS-linked entities and parcels; Napa-Vallejo Waste Management Authority link; every flow to PEDROZA unit. | \`S7_murray.csv\` |
| X1 | PUR rate & label math | Exact oz/ac per product per PUR at reported acres and at GIS acres vs CA DPR label max (per application and per year). Flags (a)–(e) in Section 7. | \`X1_pur_audit.csv\` |
| X2 | Immunity record & CPRAs | 2010–2026 enforcement history for every APN/entity; seed CE17-00030, CE26-00291..293, FCE0808-0017, PWCE2610-0005; Bordona deer-fence emails. | \`X2_enforcement.csv\`, \`X2_cpra_list.md\` |
| X3 | Water Boards & Milliken ally | CIWQS/SMARTS enrollment and farm-plan status: Region 2 Order R2-2017-0033 (032-160-084, 032-550-013, -022, 049-250-009, 049-010-037) and Region 5 ILRP (032-160-089, 032-120-032, -027). Map parcels draining to Milliken Reservoir. | \`X3_waterboard.csv\` |
| X4 | Setback & WQTPO verification | Check USGS 3DEP slope math against actual text of NCC § 18.108.025 table + 2019 WQTPO (Ord. 1438) municipal-reservoir setbacks for every vine block within 300 ft of a mapped stream; acres of vines inside setback. Apply Section 4 correction 10. | \`X4_setbacks.csv\` |
| X5 | Historic aerial planting dates | Pre-1991, 1993–2005, 2012–2019, 2020–2026 aerials (USGS EarthExplorer, UCSB FrameFinder, NAIP, ESRI Wayback) for every vine block; classify pre-1991 / 1991–2019 / post-2019 WQTPO / post-2024; clearing dates. | \`X5_planting_dates.csv\` |
| X6 | Counterparty ledger & chain of title | Bidirectional flow ledger + chain of title (transfer-tax price vs assessed, deed-of-trust beneficiary). Priority docs: 2021-0018502, 2021-0018503, 2018-0019072, 2021-0013728, 2024-0018642, 2024-0018627, 2022-0020190/-0191, 2022-0022802/-22804, 2024-0013228, LLA 2110 + water easement 2025-0005409. | \`X6_ledger.csv\` |
| X7 | Political law, Levine Act & limitations | FPPC/NetFile Form 460s for every roster person/entity × Board agendas 2021–01/06/2025 (±12 months) for Gov. Code § 84308 and § 87100 (incl. Big Ranch Vineyards rent, CA Farm Bureau, Pacific Hospitality Group, Bonita Bonita, 63 Raw Acres). CAL-ACCESS firm 1334301 revolving-door audit. Statute-of-limitations table, soonest first. | \`X7_political_and_sol.csv\` |
| X8 | Red team (Grok) | Hostile defense counsel on every Grade A/B finding from S1–S7 and X1–X7: strongest innocent explanation, document that would prove it, downgrade failures. (In v1 this was X7.) | \`X8_redteam.csv\` |
| S8 | Merge, score & rank | Merge and dedupe by APN + check; sum L1/L2/L3 acres per unit and parcel; pair with X2 immunity history and X7 soonest limitation dates. | \`NETWORK_AUDIT_RANKED.md\` |

## 6. S0 AND PER-PARCEL CHECKLIST
**S0 steps:** (1) SOS bizfile Statements of Information, all years → officers, managers, members, agent, addresses (bizfile blocks cloud IPs; run from a residential / non-rate-limited IP). (2) Assessor roll + Recorder grantor/grantee index: every APN held by any roster person or entity, current and sold since 2010. (3) CalAgPermits: every Op ID site (site ID, APN, address, planted acres, years). (4) Shared addresses → every other entity registered there.
\`parcels.csv\` columns: APN, current owner, owner unit, acquired (doc #, date), sold (doc #, date), acreage, zoning, situs (APN-only if a family home), Op ID sites on parcel, operators on parcel.

**S1–S7 run ALL checks on EVERY parcel:**
| Code | Check | Source | Violation trigger |
|---|---|---|---|
| C01 | Chain of title + price (transfer tax) + deed of trust beneficiary | Recorder | price below assessed/market; lender is a roster member; same-day linked transfers |
| C02 | Easements, LLAs, lot mergers/splits | Recorder, Public Works | benefit flowing to Pedroza unit; consideration unrecorded |
| C03 | Mapped vine acreage | County GIS vineyard layer | baseline |
| C04 | Approved ECPs/permits covering parcel, with acreage | PBES permit records | baseline |
| C05 | Vines outside any ECP | C03 minus C04 | any acreage outside ECP not cleared by C08 |
| C06 | Slope under every block | County slope / USGS 3DEP | ≥5% slope with no ECP |
| C07 | Stream class & distance from vines; required setback | Streams layer; NCC 18.108 setback table + 2019 WQTPO (Ord. 1438) | vine distance < required setback |
| C08 | Planting date of every block | X5 aerials | planted after the governing rule took effect (1991 conservation regs; 2019 WQTPO) |
| C09 | Municipal reservoir watershed (Milliken, Rector, Kimball, Bell Canyon, Hennessey) | Watershed layer | any C05/C07 hit inside one = escalate |
| C10 | Groundwater: deficient area, wells (WCR #, use type), groundwater permits, ponds (eWRIMS) | GIS, DWR, PBES, eWRIMS | irrigated vines on a domestic-only well; no groundwater permit in MST; pond with no right |
| C11 | Water Board enrollment | X3 | ≥5 vine acres in Napa River/Sonoma Creek watershed not under R2-2017-0033; irrigated ag in Region 5 not in ILRP |
| C12 | Operator ID / PUR coverage | CalAgPermits/PURs | vines with no Op ID site; PUR acres ≠ GIS acres; overlapping operators |
| C13 | Assessor improvement/vine value vs GIS structures and vine age | Assessor, GIS footprints | unassessed structures; $0 vines on blocks >3 years old |
| C14 | Building/use permits, zoning, ABC licenses vs actual use | PBES/City EnerGov, ABC | commercial use with no use permit; prohibited use by zoning; residential permits on commercial use; unlicensed alcohol sales |
| C15 | Grading/clearing without permit | X5 aerials vs permit dates | earthwork visible before permit filed/approved |
| C16 | Enforcement history | X2 | complaints closed without action; inspections signed off over visible violations |
| C17 | Board/staff decisions touching parcel while Pedroza in office | Board agendas, permit files, emails | approval issued despite visible violation; Pedroza vote/recusal |

## 7. CROSS-CUTTING ORDERS
**X1 — PUR audit.** For every PUR by every roster operator: product, EPA reg #, amount, acres treated, site planted acres, GIS acres. Compute amount/acre at reported acres AND at GIS acres. Pull the CA label maximum per application and per year. Flag: (a) over label at reported acres; (b) over label at GIS acres; (c) exactly at the label max every time (back-calculated paperwork); (d) same block reported by two operators in one period; (e) sum of operators' planted acres on a ranch > GIS acres on that ranch, by year (Circle R: Bianco 75 + Pearls 29.3 vs 73.22 GIS). Seeds: Pearls site 7E-2 (29.3 vs 7.11 ac); Heritage Torino on La Fe, June 10–11, 2026; Bianco +30 ac jump; Vinedresser 8.05 vs 1.21.

**X2 — Immunity record.** For every APN and roster entity: all code complaints, cases, inspections, NOVs, permit sign-offs, Ag Commissioner investigations, Water Board actions, 2010 to date, with disposition and closing staff member. Flag cases closed with no action where the violation is still visible on aerials. Include the May 24/31, 2022 Bordona deer-fence emails. Output a CPRA list, one request per parcel/entity, legally distinct: complaints, inspection reports, photos, staff notes, communications with Pedroza, his office or any roster member. Add CDFW CPRA for the nest survey (Section 4.3) and Recorder copies of 2018-0019072 and 2021-0013728 (Section 4.4).

**X3 — Water Boards.** Region 2 (R2-2017-0033) enrollee and farm-plan status; Region 5 ILRP coalition membership. Where status isn't public, draft the records request (do not send).

**X4 — Setbacks.** For every vine block within 300 ft of a mapped stream: stream class, slope band, required setback from code text, measured distance, shortfall in feet and acres of vines inside the setback. Seeds: 032-550-013 (46.6 ft), 032-120-032 (54.0 ft), 032-550-022 (70.6 ft), 046-351-011 (0.0 ft).

**X5 — Planting dates.** For every vine block: first year visible, with capture dates. Classify pre-1991, 1991–2019, post-2019 WQTPO, post-2024. Flag clearing/earthwork with capture date. 032-160-089 vines planted by 2014 (pre-Pedroza).

**X6 — Ledger.** One row per flow: date, from-unit, to-unit, type (land sale, loan, lease, rent, easement, LLA, labor/management, spray services, shared address, campaign contribution, permit approval, vote), value, document ID. Every C01/C02/C12/C17 hit becomes a ledger row. Include Read carry-back 2021-0018503 and Read's bond/security for the Vinedos block.

**X7 — Political law.** As in Section 5. Every match gets a limitation date.

**X8 — Red team.** For every A/B finding: best defense, record that would prove it, survives or not. Start from Section 4.

## 8. FINDING FORMAT (every session, one row per finding)
\`finding_id\` = \`NET-<session>-<APN>-<check code>-<nn>\` (e.g. NET-S1-032160084-C05-01)
Columns: finding_id, unit, APN, entity, check_code, fact (one sentence), numbers (acres/ft/oz/$), source_doc_ids_and_pull_date, innocent_explanation, defeating_record_status (held / to request), grade (A/B/C), land_impact_tier, agency, statute_code_section (from actual text), limitation_date, ledger_row_ids.

## 9. S8 — MERGE, SCORE, RANK
1. Merge all session outputs; dedupe by APN + check.
2. Per unit and per parcel: count of A/B findings by tier; vine acres exposed to removal (L2); entitled acres exposed to freeze (L1); irrigation-dependent acres exposed (L3).
3. Rank parcels by L1 acres, then L2, then L3.
4. Immunity table: each L1–L3 finding next to its X2 history (complaint ignored? approval issued over it? during Pedroza's tenure?).
5. Output \`NETWORK_AUDIT_RANKED.md\`: top 25 parcels, top findings per agency (PBES, Ag Commissioner/DPR, Water Boards, City of Napa, City of Napa Utilities, DIR, ABC), CPRA list, limitation dates sorted soonest first.
6. Draft nothing for agencies. Cyrus approves before any filing is written or sent.

## 10. DONE MEANS
- Every APN in \`parcels.csv\` has a row for every check C01–C17 (a finding, "clear", or "no record found <source> <date>").
- Every operator Op ID site is reconciled in X1.
- Every A/B finding has passed X8.
- Section 4 holds (birds, oak easements, "E. Llamas" signature, Form 700 membership dates) are resolved or marked open with the exact record needed.
- PR opened on a handoff branch. Nothing sent anywhere.
