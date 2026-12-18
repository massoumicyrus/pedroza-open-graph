# v3 master end-to-end PDF build (December 18, 2026)

## The PDF
- File: PEDROZA_NETWORK_COMPLETE_END_TO_END_v3_2026-12-18.pdf (on the box and in Cyrus's private Drive folder; the binary is not in git).
- 147 pages, 182 bookmarks, all bookmarks resolve.
- Body: 112 pages. Part 1 executive index opens with section 1.0 "New in this v3 edition (Wave-3: E9, E10, E11, plus the cross-audit reconciliations)", then 1.0a reconciliations and 1.0b code/pesticide/tax summary. Part 3 adds 3.12 (E9 dams, wells, water rights), 3.13 (E11 PPP, liens, courts, back-tax model) and 3.14 (E10 regional boards, donors, airport votes).
- Part 4: the 15 aerial timelines (11 original + 4 E5).
- Appendix from page 113: the 10 agency filings (01A-09), updated for v3. Sources are in filings_v3/.

## Scripts
- build_v3.py: builds master_v3.html and renders the body with WeasyPrint. Expects sources in /workspace/pedroza_canonical_code_inventory and working dir /workspace/gro115_v3.
- fixes.py: v2 corrections plus fixes_v3 (E9/E10/E11 cleanups and reconciliation labels).
- merge_v3.py: appends the filing PDFs and adds appendix bookmarks. fix_bm_v3 notes: the appendix parent bookmark is written with an integer page index inside /A /D; it is rewritten to a page reference after merging.
- check_v3.py: guardrail and bookmark check.
- new_front_v3.html: the v3 highlight block.

## v3 filing updates
- 01B: 937-ft 300 GPM MST well on 049-242-001; 10 missed P06-01508 Condition 6 cycles; next report due Jan. 31, 2027.
- 03: La Fe 032-160-084 added as 4th Region 5 non-member (OBJECTID 1339649), total 48.97 ac; new Part E on domestic-use wells and rights, MST well, Circle S licenses (Muse lead), Pearls water right; pond distance 440 ft.
- 04: June 28, 2023 MTC $20M vote (criminal deadline June 28, 2027) and 10 OLE Health recusals added; 1827 Clay loan count limited to the 2022 Form 700; Feb. 25, 2022 counsel statement labeled Lead / unverified.
- 05 and 06: Flores Family Estates ABC #00665334 at 1827 Clay St, Suite 100, RT 5 zone.
- 08: both back-tax estimates (roll-based floor $108,184.28 and full-value E11 model $186,931 / $226,535).
- 09: CPRA G (PBES well and MST files) and CPRA H (SWRCB Circle S license reports and DSOD records).

Personal phone and family home street addresses were scrubbed from these build files.
