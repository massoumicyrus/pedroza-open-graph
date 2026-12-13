# research/filings_2026-12-12/ — filings of December 12, 2026

Everything filed or prepared on December 12, 2026 in the Napa County / Pedroza matter, as structured records plus graph objects and edges ready for ingest. Same record shapes as data/ (objects: id, type, name, visibility, text, props, evidence_status, provenance; edges: id, from, relation, to, evidence_status, provenance). Ids already in data/index.tsv are reused (for example ENT-PERSON-PEDROZA, company:vinedos-ap-llc, person-belia-ramos); nothing in data/ is changed.

| File | What |
|---|---|
| fppc_COM-12122026-05630.json / .md | Sworn FPPC complaint COM-12122026-05630 against Alfredo Pedroza, filed Dec 12, 2026: Counts 1 (Gov. Code § 87100) and 2 (§ 87105, 2 CCR 18707) on the Dec 14, 2021 Walt Ranch vote (File 21-1269). Deadline Dec 14, 2026. Plus the unsworn 17-section research addendum (metadata). |
| cpra_26-2133_oaths_questionnaire.md | Full text of Napa County CPRA #26-2133 (submitted Dec 12, 2026, 1:03 PM PST): oath-of-office demand for 10 officials and the 91-item Schedule B questionnaire (42 conflict-of-interest, 46 Form 700, 2 land and permit, 1 late filing). |
| cpra_26-2133.json | Structured record of #26-2133 with all 91 Schedule B items parsed (item, part, official, role, date, what the record shows, record details, county files, law). Portal: https://countyofnapa.nextrequest.com/requests/26-2133. Full PDF: https://drive.google.com/file/d/17KHGYZ49TLrgmvU_rm58QmTHRqwf1nw-/view?usp=drivesdk. Timestamped copies sent to the FPPC, California DOJ (rob.bonta@doj.ca.gov) and the Napa County Civil Grand Jury. |
| grand_jury_complaint_rid23.json | Napa County Civil Grand Jury citizen complaint, Response ID 23, submitted Dec 12, 2026. |
| napa_accountability_roster.csv / .md | 29-row roster of filing officers, regional bodies, independent elected officers and department heads on notice of the 91 items, with duties and item lists. John Tuteur / Election Division is the County Form 700 filing officer; Sheryl Bratton is County Counsel; Thomas Zeleny is Chief Deputy County Counsel. |
| apn_049-250-009_filing_index.json / .md | APN 049-250-009 multi-agency complaint package and the status of all 8 filings: U.S. EPA Region 9 (filed anonymously 2:52 PM PST) and Napa County Agricultural Commissioner (filed anonymously 2:57 PM PST); 5 Gmail drafts not sent (PBES, CDFW, CalEPA / SF Bay Water Board, Ag Commissioner CPRA, Assessor); DLSE / BOFE and CSLB not filed (forms require contact information). |
| graph_objects.jsonl | 162 new objects: 91 finding, 29 role, 12 agency, 12 person, 10 complaint, 5 statement, 1 document, 1 parcel, 1 public_records_request. |
| graph_edges.jsonl | 271 new edges: 91 SCHEDULE_B_ITEM_OF, 89 CONCERNS_OFFICIAL, 29 ON_NOTICE_OF, 19 HOLDS_ROLE, 10 DEMANDS_OATH_OF, 8 CONCERNS_PARCEL, 5 FILED_WITH, 5 DRAFTED_FOR, 5 ABOUT, 3 NOTICE_SENT_TO, 1 RESPONDENT, 1 SUPPLEMENTS, 1 CONCERNS, 1 REFERENCES, 1 OWNER_OF_RECORD, 1 PRIOR_OWNER, 1 NOT_FILED_WITH. Every endpoint is either in data/ or in graph_objects.jsonl. |

## Sitting supervisors in Schedule B of #26-2133

| Supervisor | District | Items |
|---|---|---|
| Joelle Gallagher | District 1 | B-39, B-88 |
| Liz Alessio | District 2 | B-76, B-77 |
| Anne Cottrell | District 3 | B-38 |
| Amber Manfree | District 4 | B-86, B-87 |
| Belia Ramos | District 5 | B-32, B-33, B-34 |
