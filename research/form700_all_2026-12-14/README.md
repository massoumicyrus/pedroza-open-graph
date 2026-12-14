# research/form700_all_2026-12-14/ — every Napa Form 700 downloaded, Dec 2026

All Form 700 Statements of Economic Interests pulled from the Napa County DisclosureDocs portal, the City of Napa DisclosureDocs portal, and the FPPC Form 700 search portal: 12,807 filings by 2,118 filers, statement years 2014 to 2026.

| Source | Filings |
|---|---|
| Napa County (county departments, boards, special districts) | 9,472 (includes 7 earlier Pedroza downloads) |
| City of Napa | 2,643 |
| FPPC (Section 87200 filers and state-filed agencies) | 692 |

Drive copies, one PDF per filing: folder "Napa Form 700s - Individual PDFs" inside "Napa Form 700 Archive": https://drive.google.com/drive/folders/1LkO6-yT62KI9ORAOFSUq9RMVdiBPFS5h

The data files are split into numbered parts of about 700 KB because of upload size limits. Join the parts in order to get the full file, for example:
`cat graph_objects.part-*.jsonl > graph_objects.jsonl`

| File | What |
|---|---|
| form700_filings.part-01.csv ... part-07.csv | One row per filing: filer, agency, position, year, statement type, filed date, schedules present, parsed interests (business entities, income sources, loans, gifts, real property, APNs), SHA-256, Drive link. The header is in part 01. |
| graph_objects.part-01.jsonl ... part-31.jsonl | 14,925 objects: 12,807 filing (id filing:form700:<filing_id>) and 2,118 person (id person:form700-filer:<last>-<first>). |
| graph_edges.part-01.jsonl ... part-08.jsonl | 12,836 edges: 12,807 FILED_BY (filing to filer) and 29 SAME_PERSON_AS (filer to an existing person in data/, matched on first and last name, marked inferred). |
| counts.json | Counts above. |

Parsed fields come from automatic text extraction and OCR of the PDFs, so some values are noisy. Check the PDF on Drive before relying on a parsed value.
