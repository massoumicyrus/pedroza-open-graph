import os, glob
from pypdf import PdfReader, PdfWriter

W = "/workspace/v4_pbes/build"
OUT = "/workspace/pedroza_canonical_code_inventory/PEDROZA_NETWORK_COMPLETE_END_TO_END_v3_2026-12-18.pdf"
body = PdfReader(f"{W}/master_body_v3.pdf")
w = PdfWriter()
w.append(body)
n0 = len(body.pages)
app = w.add_outline_item("Appendix filings (01A–09)", n0)
titles = {
 "01A": "01A Reply to Teresa Bledsoe (PBES)",
 "01B": "01B PBES Complete Code Complaint",
 "02": "02 Agricultural Commissioner / DPR",
 "03": "03 Water Boards & City of Napa Utilities",
 "04": "04 FPPC Complaint",
 "05": "05 City of Napa Code Enforcement",
 "06": "06 CA ABC & Federal TTB",
 "07": "07 DIR / DOL Labor",
 "08": "08 Assessor & Williamson Act",
 "09": "09 Records Requests (CPRA)",
}
for f in sorted(glob.glob(f"{W}/filings_pdf/*.pdf")):
    key = os.path.basename(f).split("_")[0]
    start = len(w.pages)
    w.append(PdfReader(f))
    w.add_outline_item(titles[key], start, parent=app)
w.add_metadata({"/Title": "Pedroza Network — Complete End-to-End Report v3, December 18, 2026"})
with open(OUT, "wb") as fh:
    w.write(fh)
print("pages", len(PdfReader(OUT).pages), "body", n0)
