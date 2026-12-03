# Sheet rows: coverage_ledger

`source:sheet:1TQBG3RDM7JJ2Ahq1TNpJWCbdFZLu0zQ7vyYBv1GRUqo:1898180295` · 24 rows · [JSON](source-sheet-1tqbg3rdm7jj2ahq1tnpjwcbdfzlu0zq7vyybv1gruqo-18-285cfa5c.json)

Source object: [coverage_ledger](../sheet_tab/source-sheet-1tqbg3rdm7jj2ahq1tnpjwcbdfzlu0zq7vyybv1gruqo-18-285cfa5c.md)

<a id="row-1"></a>**row 1** `sheetrow:1TQBG3RDM7JJ2Ahq1TNpJWCbdFZLu0zQ7vyYBv1GRUqo:1898180295:1`  
ACCESS LEGEND: B=browsable web open / S=structured open API keyless / D=bulk download / R=request/paywall/in-person / X=blocked-failed at attempt time; coverage_pct = resolved/source_record_count*100, else NULL (pending pull)

<a id="row-2"></a>**row 2** `sheetrow:1TQBG3RDM7JJ2Ahq1TNpJWCbdFZLu0zQ7vyYBv1GRUqo:1898180295:2`  
source_id | custodian | url | access_B_S_D_R_X | kind | source_record_count | retrieved | parsed | resolved | missing | coverage_pct | note

<a id="row-3"></a>**row 3** `sheetrow:1TQBG3RDM7JJ2Ahq1TNpJWCbdFZLu0zQ7vyYBv1GRUqo:1898180295:3`  
SRC-LEGISTAR-BODIES | Clerk of the Board | https://webapi.legistar.com/v1/napa/bodies | S | api | 23 | 23 | 23 | 23 | 0 | 100 | 23 bodies fetched to /tmp/napa_votes/bodies.json. BodyId/Name/Members captured.

<a id="row-4"></a>**row 4** `sheetrow:1TQBG3RDM7JJ2Ahq1TNpJWCbdFZLu0zQ7vyYBv1GRUqo:1898180295:4`  
SRC-LEGISTAR-EVENTS | Clerk of the Board | https://webapi.legistar.com/v1/napa/events | S | api | 832 | 832 | 832 | 832 | 0 | 100 | 832 events fetched to /tmp/napa_votes/events.json. Per-body/year tabulated.

<a id="row-5"></a>**row 5** `sheetrow:1TQBG3RDM7JJ2Ahq1TNpJWCbdFZLu0zQ7vyYBv1GRUqo:1898180295:5`  
SRC-LEGISTAR-MATTERS | Clerk of the Board | https://webapi.legistar.com/v1/napa/matters | S | api | 7531 | 7531 | 7531 | 7531 | 0 | 100 | 7531 matters paged skip=0..7000 to mcount.log. Status: Agenda Ready 7231, Passed 300.

<a id="row-6"></a>**row 6** `sheetrow:1TQBG3RDM7JJ2Ahq1TNpJWCbdFZLu0zQ7vyYBv1GRUqo:1898180295:6`  
SRC-LEGISTAR-EVENTITEMS-VOTES | Clerk of the Board | https://webapi.legistar.com/v1/napa/events/{id}/eventitems + /eventitems/{eiid}/votes | S | api |  | 40 | 40 | 8 |  |  | PROBE ONLY: 2 BOS events (967,1052): 4+4 collective_with_votes, 20+20 individual. /matters/{id}/votes 404. Full denominator PENDING task_0011.

<a id="row-7"></a>**row 7** `sheetrow:1TQBG3RDM7JJ2Ahq1TNpJWCbdFZLu0zQ7vyYBv1GRUqo:1898180295:7`  
SRC-LEGISTAR-AGENDAS | Clerk of the Board | https://napa.legistar.com + http://napa.legistar1.com/napa/meetings/...pdf | B | agenda-pdf | 7531 | 9 | 9 | 9 | 7522 | 0.12 | 9 Walt Ranch matters agenda PDFs linked via EventAgendaFile/EventInSiteURL. 6-matter chain reconstructed. Remainder unpulled.

<a id="row-8"></a>**row 8** `sheetrow:1TQBG3RDM7JJ2Ahq1TNpJWCbdFZLu0zQ7vyYBv1GRUqo:1898180295:8`  
SRC-AGENDACENTER | Clerk of the Board | https://www.napacounty.gov/AgendaCenter | B | agenda-html |  | 0 | 0 | 0 |  |  | 30 advisory bodies, no votes, agenda PDFs only per task_0011. Unpulled.

<a id="row-9"></a>**row 9** `sheetrow:1TQBG3RDM7JJ2Ahq1TNpJWCbdFZLu0zQ7vyYBv1GRUqo:1898180295:9`  
SRC-GIS-PARCEL | Napa County Assessor + GIS | napa GIS parcel layer (public-domain per chain) | D | gis | 51300 | 0 | 0 | 0 | 51300 | 0 | ~51.3k parcels per chain. Parcel-agent inventory PENDING task_0002. Walt Ranch 6 parcels ~405ac.

<a id="row-10"></a>**row 10** `sheetrow:1TQBG3RDM7JJ2Ahq1TNpJWCbdFZLu0zQ7vyYBv1GRUqo:1898180295:10`  
SRC-ASSESSOR-ROLL | Napa County Assessor | assessor roll | R | roll |  | 0 | 0 | 0 |  |  | APN owner/values. PENDING task_0002.

<a id="row-11"></a>**row 11** `sheetrow:1TQBG3RDM7JJ2Ahq1TNpJWCbdFZLu0zQ7vyYBv1GRUqo:1898180295:11`  
SRC-RECORDER-IDX | Napa County Recorder | recorder grantor/grantee index 1848-present | R | index |  | 0 | 0 | 0 |  |  | May 28 2021 grant deed + Oct 2021 refi DOT + subordination PENDING pull task_0002.

<a id="row-12"></a>**row 12** `sheetrow:1TQBG3RDM7JJ2Ahq1TNpJWCbdFZLu0zQ7vyYBv1GRUqo:1898180295:12`  
SRC-SOS-BIZFILE | CA Secretary of State | https://bizfile.sos.ca.gov | X | entity-reg |  | 0 | 0 | 0 |  |  | BLOCKED 2026-11-02: direct bizfile 429. Vinedos Articles/SOI, 40 entities NEEDS-MANUAL-SOS-PULL. task_0003.

<a id="row-13"></a>**row 13** `sheetrow:1TQBG3RDM7JJ2Ahq1TNpJWCbdFZLu0zQ7vyYBv1GRUqo:1898180295:13`  
SRC-SOS-CALACCESS | CA Secretary of State | https://cal-access.sos.ca.gov bulk | X | finance-bulk |  | 0 | 0 | 0 |  |  | BLOCKED 2026-11-02: 403. $9.9k Read, $5k PAC, $7,960 payments PENDING. task_0006.

<a id="row-14"></a>**row 14** `sheetrow:1TQBG3RDM7JJ2Ahq1TNpJWCbdFZLu0zQ7vyYBv1GRUqo:1898180295:14`  
SRC-FPPC-PORTAL | FPPC | fppc portal + enforcement | B | ethics |  | 0 | 0 | 0 |  |  | Mar 2022 case per chain. Forms 700/460/497/496/410 PENDING task_0006.

<a id="row-15"></a>**row 15** `sheetrow:1TQBG3RDM7JJ2Ahq1TNpJWCbdFZLu0zQ7vyYBv1GRUqo:1898180295:15`  
SRC-FEC | FEC | fec.gov | B | finance |  | 0 | 0 | 0 |  |  | PENDING task_0006.

<a id="row-16"></a>**row 16** `sheetrow:1TQBG3RDM7JJ2Ahq1TNpJWCbdFZLu0zQ7vyYBv1GRUqo:1898180295:16`  
SRC-MSRB-EMMA | MSRB | emma.msrb.org | B | bonds |  | 0 | 0 | 0 |  |  | PENDING task_0005.

<a id="row-17"></a>**row 17** `sheetrow:1TQBG3RDM7JJ2Ahq1TNpJWCbdFZLu0zQ7vyYBv1GRUqo:1898180295:17`  
SRC-USASPENDING | Treasury/GSA | usaspending.gov + sam.gov | B | awards |  | 0 | 0 | 0 |  |  | PENDING task_0005.

<a id="row-18"></a>**row 18** `sheetrow:1TQBG3RDM7JJ2Ahq1TNpJWCbdFZLu0zQ7vyYBv1GRUqo:1898180295:18`  
SRC-OPENBUDGET | Auditor-Controller | open budget FY25-26 | B | budget |  | 0 | 0 | 0 |  |  | FY25-26 per chain: $811.65M gov + $137.41M special + $255.69M enterprise. PENDING task_0005.

<a id="row-19"></a>**row 19** `sheetrow:1TQBG3RDM7JJ2Ahq1TNpJWCbdFZLu0zQ7vyYBv1GRUqo:1898180295:19`  
SRC-OPENGOV | Purchasing | opengov bids/contracts | B | procurement |  | 0 | 0 | 0 |  |  | Contracts/bids/amendments/payments, airport leases, waste franchises. PENDING task_0005.

<a id="row-20"></a>**row 20** `sheetrow:1TQBG3RDM7JJ2Ahq1TNpJWCbdFZLu0zQ7vyYBv1GRUqo:1898180295:20`  
SRC-COURTS | Napa Superior / PACER | pacer + superior court | R | courts |  | 0 | 0 | 0 |  |  | No verified indictment Nov 2026 per chain. PENDING task_0008.

<a id="row-21"></a>**row 21** `sheetrow:1TQBG3RDM7JJ2Ahq1TNpJWCbdFZLu0zQ7vyYBv1GRUqo:1898180295:21`  
SRC-JESSUP-WEB | Jessup Cellars | https://www.jessupcellars.com | B | business-web | 1 | 1 | 1 | 1 | 0 | 100 | VERIFIED 2026-11-02: [street address omitted] Yountville CA 94599, [phone number omitted], Napa Green. task_0003.

<a id="row-22"></a>**row 22** `sheetrow:1TQBG3RDM7JJ2Ahq1TNpJWCbdFZLu0zQ7vyYBv1GRUqo:1898180295:22`  
SRC-NCFB-WEB | Napa County Farm Bureau | https://www.napafarmbureau.org | B | advocacy-web | 1 | 1 | 1 | 1 | 0 | 100 | VERIFIED 2026-11-02: [street address omitted] Napa CA 94599, [phone number omitted], est 1913. Split org/PAC/foundation.

<a id="row-23"></a>**row 23** `sheetrow:1TQBG3RDM7JJ2Ahq1TNpJWCbdFZLu0zQ7vyYBv1GRUqo:1898180295:23`  
SRC-NV2050-WEB | Napa Vision 2050 | https://www.napavision2050.org | B | nonprofit-web | 1 | 1 | 1 | 1 | 0 | 100 | VERIFIED 2026-11-02: [mailing address omitted] Yountville CA 94599, 501(c)(4) est Jan 2015, litigation archive.

<a id="row-24"></a>**row 24** `sheetrow:1TQBG3RDM7JJ2Ahq1TNpJWCbdFZLu0zQ7vyYBv1GRUqo:1898180295:24`  
SRC-MEDIA-8SHOT | Media/screenshots (8 claims, 65% overlap claim) | user-provided screenshots | R | media | 8 | 0 | 0 | 0 | 8 | 0 | PENDING task_0009. Firsthand vs gov vs media kept separate.

