# Master end-to-end PDF v2 — build scripts and index (December 18, 2026)

Output (not committed; the PDF binary stays out of git, same as v1):
- Box: /workspace/pedroza_canonical_code_inventory/PEDROZA_NETWORK_COMPLETE_END_TO_END_v2_2026-12-18.pdf
- Google Drive (Cyrus, private folder 17OKTIJoQlyTl6W6i_S-DbuoU-0kr7R96): https://drive.google.com/file/d/1BAleeJx0sfgc9JkMUsN23JyKtpnXCiMs/view

## The PDF
- 121 pages, 3,841,773 bytes, 152 bookmarks, all bookmarks resolve.
- Body: 90 pages. Part 1 executive index (with the new section 1.0 "New in this v2 edition"), Part 2 full write-up, Part 3 sweep-by-sweep deep dives including E1-E8 (sections 3.1-3.11), Part 4 the 15 aerial timelines (11 original + 4 E5), page 82 on.
- Appendix: 31 pages, from page 91. The 10 ready-to-file agency complaints (v2 pack), corrected.

## Scripts
- build_v2.py: builds the body HTML (master_v2.html) and renders master_body_v2.pdf with WeasyPrint.
- fixes.py: all cross-audit corrections and redactions applied to the source text.
- new_front.html, front1-3.html: front matter. css.txt: styles.
- merge_v2.py: appends the corrected filing PDFs and adds the appendix bookmarks.
- After merging, the appendix parent bookmark destination is rewritten from a page index to a page reference (pypdf outline quirk).

## Corrections applied in v2
- Removed: Vinedos Distribution LLC, CAL-ACCESS 1334301, Vinedresser Ranch 155, E.D. Cal. CSPA v. Northern Recycling, the 2344 Old Sonoma Rd section 1090 claim.
- 032-550-014 appears only as the CE26-00291 clerical-error note (correct APN 032-160-084).
- Hernandez v. Clover Flat shown as terminated Sept. 11, 2025. Pearls DOL WHD 1861047 counted once.
- CSPA v. Clover Flat consent-decree amount and River Watch $42,500 marked Lead / Grade B pending docket PDFs.
- Clover Flat 25CV001855: about $6.6M restoration + $100,000 civil penalty (about $6.7M total).
- 032-120-032 pond 0.31 ac (County Water_Bodies polygon 166586); added the 36.9 ft tributary hit and the 0.091 ac encroachment onto 032-480-028.
- PRA criminal SOL cited as Gov. Code section 91011. Williamson Act vote dated Dec. 18, 2018.
- 049-242-001 stated as 3.373 ac outside P21-00241. No Levine Act count on pre-2023 Board votes.
- Family residence addresses replaced with APNs across the PDF. No personal phone or mailing address.
