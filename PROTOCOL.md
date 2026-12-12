# Napa County Accountability — Unified Multi-Model Protocol

Every model (Claude, GPT, Gemini, Grok, Kimi, others) working on this investigation follows this file.

## 1. Canonical source of truth

- **The only canonical repo is `https://github.com/massoumicyrus/pedroza-open-graph`, branch `main`.**
- `object-graph-public` is the MiscSubjects product/demo site (API docs, contracts, measurements). It holds **no Napa findings**. Do not sync findings against it.
- Before producing findings: `git fetch origin && git checkout main && git pull`, and put `git rev-parse HEAD` in your output header.
- Never push to `main` directly. Use a branch `handoff/YYYY-MM-DD-<model>-<topic>` plus a PR, or add `handoffs/YYYY-MM-DD-<model>-<topic>.json`.
- Merge open PRs into `main` promptly, so there is one state to sync against. No long-lived side branches.

## 2. Where things live

**Michael Murray is canonical connective tissue** between Pedroza, his donors and the waste-franchise tree. Before answering anything about Murray, NRWS or waste franchises, read `research/murray_nrws/` plus `graph/article/article-murray-*` and `graph/official_custodian/source-murray-*`.

| Path | What |
|---|---|
| `inventory/Napa_Supervisors_COI_and_Form700_Inventory_vX.Y.{json,md,pdf,docx}` | **The findings.** The JSON is the source of truth; the rest are builds of it. |
| `tools/inventory.py` | Builds the inventory files. Edit the items there, bump `VER`, rerun. |
| `complaints/YYYY-MM-DD/` | Complaint drafts (narrative and exhibits) that the inventory items cite |
| `handoff/YYYY-MM-DD/` | CPRA register, letters, filed wording |
| `handoffs/` | Cross-model handoff diffs (section 6) |
| `research/` | Verified research packages pending full graph ingest — **read `research/README.md` first** (Murray/NRWS canonical package; Altura split / Atlas Peak parcels GeoJSON + holdings) |
| `inventory/Napa_Supervisors_Substantive_COI_and_Form700_Report_vX.Y.{json,md}` | Grok Bot supervisor COI / Form 700 report (all five supervisors) |
| `data/`, `graph/` | Public export of the live graph (`tools/export.py`), ~227k objects |
| `tools/redact.py` | Removes family-home street addresses. **Run it after every export and before every commit.** `--check` exits 1 if any address remains. |

Versioning: minor (`v1.1`) for new items or grade changes; major (`v2.0`) for schema or scope changes. Never overwrite an older version.

## 3. Item schema (every entry)

- IDs: `COI-<OFFICIAL>-<###>`, `F700-<OFFICIAL>-<###>`. Never renumber.
- Fields: `id`, `official`, `role`, `track` (`COI` | `FORM_700`), `grade`, `title`, `sol_deadline`, `statutes`, `elements` (element → primary fact), `primary_records`, `confirming_record_needed` (null for A), `inferred_flags`, `land_nexus`.
- Grades:
  - **A**: proven on the face of primary records
  - **B**: proven except for one named confirming record
  - **C**: turns on an open fact or legal question
  - **EXPIRED ⌛**: past the 5-year administrative period (Gov. Code § 91000.5) unless tolled

## 4. Analytical and evidence rules

- Put land first: parcels, vineyard permits, the 500-ft materiality rule (2 CCR 18702.2(a)(7)) and land-value effects. Weigh them alongside votes, loans, income sources and Levine Act (§ 84308) contributions.
- Final-form findings only: no withdrawn items, no process diaries, no hedging.
- Keep graded items separate from checked-and-cleared items. Never fabricate a citation, date, name or count.
- Name people and entities from public records.

## 5. Redaction and hygiene

- Never include the requester's mailing address or e-mail.
- Never publish family-home street addresses: cite APN 049-250-009, APN 061-151-008 and the 2023–25 residence (Doc 2023-0010217) by APN or document number only. `tools/redact.py` enforces this.
- Never cite the requester as a source in public or agency-facing outputs.
- Never send e-mail, file CPRAs or complaints, or push to GitHub without the owner's explicit approval.

## 6. Handoff diff (end of every research round)

`handoffs/YYYY-MM-DD-<model>-<topic>.json` with `synced_commits`, `added_ids`, `upgraded_ids` (old → new grade, plus the record that did it) and `next_confirming_records`.
