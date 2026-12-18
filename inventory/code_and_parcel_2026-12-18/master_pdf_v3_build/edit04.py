
import glob, os
os.chdir('/workspace/gro115_v3/filings')
def edit(prefix, pairs=(), append_before=None, add=None):
    f = glob.glob(prefix + '*.md')[0]
    t = open(f).read()
    for a, b in pairs:
        if a not in t:
            print('MISSING in', f, ':', a[:100]); continue
        t = t.replace(a, b, 1)
    if append_before:
        assert append_before in t, (f, append_before)
        t = t.replace(append_before, add + append_before, 1)
    open(f, 'w').write(t)
    print('edited', f)

edit('04_', pairs=[
 ("limit loan-omission counts to **the specific filing years the loan remained outstanding (2022, 2023, and 2024)** under Gov. Code §§ 87206–87207.",
  "limit loan-omission counts to **the specific filing years the loan remained outstanding** under Gov. Code §§ 87206–87207. **Updated December 18, 2026:** on 2022-0020191 the borrowers were **Alfredo and Brenda Pedroza personally**, with the Flores Martinez Trust as co-buyer, and **Leodegario Flores Martinez personally** was the lender; Napa Valle LLC was not a borrower. The loan was outstanding **53 days in 2022 only**, so the loan non-disclosure count covers the **2022 Annual Form 700 only** (criminal SOL April 4, 2027)."),
 ("| **2** | **Mar. 31, 2027** |", "| **NEW (CRIMINAL)** | **Jun. 28, 2027 (192 days)** | **4-yr criminal SOL (Gov. Code § 91011)**; 5-yr FPPC § 91000.5 to Jun. 28, 2028 | **Jun. 28, 2023 MTC vote allocating $20,000,000 RM3 cash to SR-29 Soscol Junction** (File 23-0760, Res. 4583) while PHG paid Pedroza $10,000+ |\n| **2** | **Mar. 31, 2027** |"),
], append_before="### Relief Requested",
add="""### Count 8 (Added December 18, 2026): June 28, 2023 MTC $20,000,000 Soscol Junction Allocation While Paid by Pacific Hospitality Group
- **Record:** MTC Legistar **Event 5740**, Agenda Item **11b.**, File **23-0760**, **MTC Resolution No. 4583** (RM3 Project #27). On **June 28, 2023**, **MTC Chair Alfredo Pedroza voted AYE** (18 voting, adopted, zero recusals) to allocate **$20,000,000** in RM3 capital funds to NVTA for **SR-29 Improvements – Soscol Junction**, next to PHG's Meritage Resort & Spa. Pedroza's signed 2023 Annual Form 700 discloses PHG as a source of $10,000+ income. The earlier April 27, 2022 RM3 letter of no prejudice (22-0544) was only preliminary.
- **Deadlines:** criminal Gov. Code § 91011 — **June 28, 2027**; FPPC administrative § 91000.5 — June 28, 2028.
- **Same roll call:** $20,000,000 to NVTA's Vine Transit Maintenance Facility (Res. 4584) and $26,000,000 to the Contra Costa Transportation Authority (Res. 4585, 4586), which later paid Dodd & Chaaban Strategies LLC (1478998) $35,000 in 2025–2026.

### Count 9 (Added December 18, 2026): Ten OLE Health Recusals Show Pedroza Knew the Recusal Rule
- Verbatim Board minutes show Pedroza recused and left the Board Chambers **10 times** on **OLE Health** items (his spouse's employer): June 4, 2019; Oct. 22, 2019 ($0 no-cost lease); June 23, 2020; March 23, 2021; Sept. 14, 2021; Nov. 16, 2021; March 1, 2022; July 26, 2022 ($4,184 past-due invoice); May 16, 2023; July 18, 2023. He missed one recusal on May 14, 2019.
- He recused **zero** times on matters benefiting PHG, his own 8-year $10,000+/yr client. This goes to whether he acted "knowingly and willfully" (Gov. Code § 91000).

### Late and Incomplete Regional Form 700s (GSFA and RCRC)
- GSFA assuming-office Form 700 filed 50 days late with a blank lender on 1827 Clay St; RCRC/GSCA assuming-office Form 700 filed 65 days late and omitting 2119 Monticello Rd and the Lee Family Trust loan; leaving Form 700 filed 27 days late. FPPC windows run 2028–2030.

---

""")
