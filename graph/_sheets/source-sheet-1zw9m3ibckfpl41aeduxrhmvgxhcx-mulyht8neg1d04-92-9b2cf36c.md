# Sheet rows: WORK_INVENTORY_NEXT

`source:sheet:1zw9M3IbckFPL41aeDUxrHmvGXHCX_muLyht8NEG1d04:928634914` · 11 rows · [JSON](source-sheet-1zw9m3ibckfpl41aeduxrhmvgxhcx-mulyht8neg1d04-92-9b2cf36c.json)

Source object: [WORK_INVENTORY_NEXT](../sheet_tab/source-sheet-1zw9m3ibckfpl41aeduxrhmvgxhcx-mulyht8neg1d04-92-9b2cf36c.md)

<a id="row-1"></a>**row 1** `sheetrow:1zw9M3IbckFPL41aeDUxrHmvGXHCX_muLyht8NEG1d04:928634914:1`  
work_id | work_item | exact_source_or_file | what_done | what_remains | zero_context_handoff

<a id="row-2"></a>**row 2** `sheetrow:1zw9M3IbckFPL41aeDUxrHmvGXHCX_muLyht8NEG1d04:928634914:2`  
W-01 | Pedroza per-vote record 2021-2024 | /tmp/napa_votes/w6.py + events.json BOS 206 events + minutes PDFs | 6/206 BOS events probed (967/1052/1053/1057/1059/1065 w/ agenda_items/matter_linked/coll/indiv); 7531 matters counted | Run w6.py over remaining 200 BOS events: /events/{id}/eventitems then /eventitems/{eid}/votes; pull 6 Walt minutes PDFs for mover/seconder/tally (all null in API) | ZERO CONTEXT: Napa Legistar BASE https://webapi.legistar.com/v1/napa; EventIds 967,1052,1053,1057,1059,1065 in /tmp/napa_votes/w6a.log w6b.log; script /tmp/napa_votes/w6.py argv event IDs

<a id="row-3"></a>**row 3** `sheetrow:1zw9M3IbckFPL41aeDUxrHmvGXHCX_muLyht8NEG1d04:928634914:3`  
W-02 | Walt 3-2 + 4-0 named votes | napa.legistar.com MeetingDetail EventIds 967 + 1065 minutes PDF + video 414683/438271 | Motion texts captured: M3520 deny appeal 17,137 oaks; M5162 adopt amended BW,DD; histories mover/seconder null | Open MeetingDetail LEGID 967 + 1065, download minutes PDF, record per-member yes/no/recused/absent for 3-2 and 4-0; cite page | ZERO CONTEXT: Matter 3520 File 21-1269 Event 967; Matter 5162 File 22-1388 Event 1065 enact R-2022-101; histories 90047 + 180282

<a id="row-4"></a>**row 4** `sheetrow:1zw9M3IbckFPL41aeDUxrHmvGXHCX_muLyht8NEG1d04:928634914:4`  
W-03 | 26/40 donor overlap verification | Napa portal + SOS CAL-ACCESS + FEC + outputs/task_0006-campaign-ethics-inventory.md | Portal/form inventory only; 65% + Read $9.9k + Farm $5k/$7960 + FPPC Mar22 ALL UNVERIFIED | Per task_0006 runbook: Napa Registrar filings 460 Sched A per cmte+cycle; CAL-ACCESS contrib search Read/Farm Bureau; FEC individual search; FPPC case portal Mar22; match log + recompute % | ZERO CONTEXT: Form 410/460/497/496/700 cheat-sheet in outputs/task_0006; S1-S9 source homes; DOCUMENTED only w/ cmte ID+period+line cite

<a id="row-5"></a>**row 5** `sheetrow:1zw9M3IbckFPL41aeDUxrHmvGXHCX_muLyht8NEG1d04:928634914:5`  
W-04 | Vinedos AP LLC SOS + deed corroboration | CA SOS bizfile + Napa Recorder + Assessor; Soda doc index | $2M May28-2021 + $2.7M refi + Llamas mgr + Pedroza-home address documented-in-chain only; SOS 429 blocked | Manual SOS pull: Articles + SOIs (entity no, managers, addresses); Recorder: grant deed + 2 DOTs + subordination (recording nos, APNs); Assessor 6-parcel short report | ZERO CONTEXT: ENT-ORG-VINEDOS-AP-LLC; 6 parcels ~405ac adjacent Walt; NEVER merge Jessup Cellars org vs Mark Jessup person; aliases preserved

<a id="row-6"></a>**row 6** `sheetrow:1zw9M3IbckFPL41aeDUxrHmvGXHCX_muLyht8NEG1d04:928634914:6`  
W-05 | Airport + waste beneficiary graph | Legistar matters (~1000 substring hits need manual review) + NVWMA/UVWMA minutes + MSRB + FAA | Matter counts only: ALUC 35, NVWMA 360, UVWMA 216; contracts/leases/franchises NOT pulled; voice-vote gap | Enumerate BOS airport matters + ALUC 35 + NVWMA/UVWMA minutes PDFs; extract lessee/concessionaire/franchisee + dollars + votes; link to W-03 donors | ZERO CONTEXT: NVWMA BodyId 191, UVWMA BodyId 231, ALUC BodyId 240; webapi.legistar.com/v1/napa; MSRB EMMA; FAA grants

<a id="row-7"></a>**row 7** `sheetrow:1zw9M3IbckFPL41aeDUxrHmvGXHCX_muLyht8NEG1d04:928634914:7`  
W-06 | 3162 Vichy parcel/permit/contract | Assessor + PBES + ABC/TTB/CSLB/Water + Gmail/Drive; outputs/task_0007-landuse-ag-inventory.md | Portal inventory only; 9ac/5ac + $8k vs $3k + Jessup 10yr via Llamas + eutypa + fires ALL UNVERIFIED | Per task_0007 runbook: Assessor APN; PBES Use Permit+ECPA+EIR/MMRP; ABC/TTB/CSLB lookups; CalWATRS; Gmail Drive Jessup Llamas Vichy Little; PCA/lab for eutypa | ZERO CONTEXT: S1-S12 source homes in task_0007; address != APN; broker email != contract; AVA rule != price

<a id="row-8"></a>**row 8** `sheetrow:1zw9M3IbckFPL41aeDUxrHmvGXHCX_muLyht8NEG1d04:928634914:8`  
W-07 | Chronicle/LAT/Vision/Soda citation index | sfchronicle/latimes/napavision2050/sodacanyonroad search; outputs/task_0009-media-personal-inventory.md | 3-bucket inventory only; all cites + 8 shots/65% UNVERIFIED; F1-F8 vs G1-G6 vs M1-M5 separated | Per task_0009 runbook: MEDIA_ROW per article (byline+date+URL+quote); screenshot hashes + match log; GOVROW per case (no+date+receipt); recompute % from log | ZERO CONTEXT: Buckets F firsthand / G gov-record / M media-claim NEVER mixed; preceded=temporal fact, caused=inference

<a id="row-9"></a>**row 9** `sheetrow:1zw9M3IbckFPL41aeDUxrHmvGXHCX_muLyht8NEG1d04:928634914:9`  
W-08 | BOS 200/206 + NVWMA voice-vote completion | /tmp/napa_votes/events.json + vcount.py + minutes PDFs | 6/206 probed; vcount.log empty; w6.py verified-method pending run | Extend w6.py to all BOS 206 + Flood 75 + NVWMA 52 + UVWMA 30 + TAG 38 + ALUC 33; NVWMA/UVWMA minutes manual; output bos_votes_per_year.json | ZERO CONTEXT: /tmp/napa_votes/bodies.json 23 bodies; events.json 832; mcount.log 7531; bodies+events counts in NAPA_STEER rows 28-57

<a id="row-10"></a>**row 10** `sheetrow:1zw9M3IbckFPL41aeDUxrHmvGXHCX_muLyht8NEG1d04:928634914:10`  
W-09 | Canonical JSON → NAPA_OBJECTS fill | ~/outputs/napa_canonical_task0010/*.json + https://docs.google.com/spreadsheets/d/1TQBG3RDM7JJ2Ahq1TNpJWCbdFZLu0zQ7vyYBv1GRUqo/edit | 10 tabs verified (juris 13 inst 23 ledger 23 objs 20 rels 12 events 11 txns 5 decs 6 docs 6 ev 10); NAPA_OBJECTS headers only | Append jurisdictions/institutions/ledger/objects/relations/events/transactions/decisions/documents/evidence rows from batch_*.json + range_*.json into user sheet NAPA_OBJECTS tab | ZERO CONTEXT: Local ~/outputs/napa_canonical_task0010/ batch_all.json + ranges.json + to_sheets.py; target tab NAPA_OBJECTS A1:J1 headers live

<a id="row-11"></a>**row 11** `sheetrow:1zw9M3IbckFPL41aeDUxrHmvGXHCX_muLyht8NEG1d04:928634914:11`  
W-10 | Explicit $ line: donor→vote→benefit | W-02 + W-03 + W-05 joined temporally | NOT STARTED — correlation baseline + money line both unproven | Join: donor(date,amount,cmte) → official → decision(date,action) → beneficiary(entity/parcel) → benefit(dollars/permit/contract); require filing+minutes cites per edge; label DOCUMENTED vs INFERRED | ZERO CONTEXT: Template in outputs/task_0006 section 5; rule: contrib date < decision date = temporal fact; influenced = inference, never finding

