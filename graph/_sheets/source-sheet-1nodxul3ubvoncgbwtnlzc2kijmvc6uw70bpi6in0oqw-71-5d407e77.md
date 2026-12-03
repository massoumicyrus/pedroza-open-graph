# Sheet rows: Graph model contract

`source:sheet:1nodXUL3ubvOnCgBwTNlZC2KijmVc6uW70Bpi6iN0Oqw:71001302` · 30 rows · [JSON](source-sheet-1nodxul3ubvoncgbwtnlzc2kijmvc6uw70bpi6in0oqw-71-5d407e77.json)

Source object: [Graph model contract](../sheet_tab/source-sheet-1nodxul3ubvoncgbwtnlzc2kijmvc6uw70bpi6in0oqw-71-5d407e77.md)

<a id="row-1"></a>**row 1** `sheetrow:1nodXUL3ubvOnCgBwTNlZC2KijmVc6uW70Bpi6iN0Oqw:71001302:1`  
KEY | PURPOSE | MACHINE RULE

<a id="row-2"></a>**row 2** `sheetrow:1nodXUL3ubvOnCgBwTNlZC2KijmVc6uW70Bpi6iN0Oqw:71001302:2`  
Mission | Decision-centered public-accountability graph | Map public decisions, scarce allocations, direct/indirect beneficiaries, documentary incentives, controlling entities and possible conflicts. Recompute when evidence arrives.

<a id="row-3"></a>**row 3** `sheetrow:1nodXUL3ubvOnCgBwTNlZC2KijmVc6uW70Bpi6iN0Oqw:71001302:3`  
Scope | Official public business, public disclosures and business interests | Do not collect private contact details, private social-media content, sensitive personal dossiers or infer familial relationships without authoritative published records.

<a id="row-4"></a>**row 4** `sheetrow:1nodXUL3ubvOnCgBwTNlZC2KijmVc6uW70Bpi6iN0Oqw:71001302:4`  
Unit | Evidence-preserving event and relation graph | Never substitute narrative summaries for individual dated sourced events.

<a id="row-5"></a>**row 5** `sheetrow:1nodXUL3ubvOnCgBwTNlZC2KijmVc6uW70Bpi6iN0Oqw:71001302:5`  
Start nodes | All decision actions within official tenure | Include approvals, denials, recusals, absences, consent items, delegates, regional bodies, amendments, reversals.

<a id="row-6"></a>**row 6** `sheetrow:1nodXUL3ubvOnCgBwTNlZC2KijmVc6uW70Bpi6iN0Oqw:71001302:6`  
Decision fields | decision_id, body_id, date, agenda_id, type, action, legal_authority | Include affirmative/negative positions and record of how vote was established.

<a id="row-7"></a>**row 7** `sheetrow:1nodXUL3ubvOnCgBwTNlZC2KijmVc6uW70Bpi6iN0Oqw:71001302:7`  
Scarcity fields | award_value, exclusivity, duration, substitute_count, waiver, competition, comparator | Scarcity and materiality are investigative prioritization factors, not proof of crime.

<a id="row-8"></a>**row 8** `sheetrow:1nodXUL3ubvOnCgBwTNlZC2KijmVc6uW70Bpi6iN0Oqw:71001302:8`  
Recipient resolution | decision→direct_recipient→owner/manager/affiliate/subcontractor/payee | Require dated documentary edges; avoid name-only identity joins.

<a id="row-9"></a>**row 9** `sheetrow:1nodXUL3ubvOnCgBwTNlZC2KijmVc6uW70Bpi6iN0Oqw:71001302:9`  
Incentive resolution | public contribution, gift, declared interest, behested payment, paid service, documented advocacy | Preserve currency, date, legal category, source and directionality. Do not equate contribution with improper influence.

<a id="row-10"></a>**row 10** `sheetrow:1nodXUL3ubvOnCgBwTNlZC2KijmVc6uW70Bpi6iN0Oqw:71001302:10`  
Traversal | Up to 2 degrees by default, expand only along documented public-business edges | From decision to recipient to controller; independently from official to disclosed donor/interest to entity; join on authoritative identity.

<a id="row-11"></a>**row 11** `sheetrow:1nodXUL3ubvOnCgBwTNlZC2KijmVc6uW70Bpi6iN0Oqw:71001302:11`  
Hypothesis | Candidate overlap is a question, never a fact | Each hypothesis must include alternative benign explanations, evidentiary gaps and disconfirming evidence.

<a id="row-12"></a>**row 12** `sheetrow:1nodXUL3ubvOnCgBwTNlZC2KijmVc6uW70Bpi6iN0Oqw:71001302:12`  
Prioritization | Decision-linked benefit/materiality and evidence gap | Rank by transaction value, scarcity, official involvement, temporal proximity, documentary corroboration, and tractability; not presumed guilt.

<a id="row-13"></a>**row 13** `sheetrow:1nodXUL3ubvOnCgBwTNlZC2KijmVc6uW70Bpi6iN0Oqw:71001302:13`  
Evidence | Every material edge references document, exact locator, quote/field, accessed_at | Preserve source bytes/hash if authorized, original URLs, collection provenance and version.

<a id="row-14"></a>**row 14** `sheetrow:1nodXUL3ubvOnCgBwTNlZC2KijmVc6uW70Bpi6iN0Oqw:71001302:14`  
Epistemic status | VERIFIED, REPORTED, INFERRED, DISPUTED, REFUTED, UNKNOWN | Do not promote INFERRED to VERIFIED solely through additional graph traversals.

<a id="row-15"></a>**row 15** `sheetrow:1nodXUL3ubvOnCgBwTNlZC2KijmVc6uW70Bpi6iN0Oqw:71001302:15`  
Identity resolution | Legal entity IDs, SOS numbers, contract/vendor IDs, recorded APN and exact dates | Distinct humans with same names remain distinct without primary-source matching.

<a id="row-16"></a>**row 16** `sheetrow:1nodXUL3ubvOnCgBwTNlZC2KijmVc6uW70Bpi6iN0Oqw:71001302:16`  
Negative data | Absence, no-vote, denied award, lost bid, no disclosed financial tie | Keep search scope and date; do not treat no observed record as proof none exists.

<a id="row-17"></a>**row 17** `sheetrow:1nodXUL3ubvOnCgBwTNlZC2KijmVc6uW70Bpi6iN0Oqw:71001302:17`  
Money semantics | Proposed, approved, obligated, invoiced, paid, refunded, projected | Never sum inconsistent money types or treat a ceiling or MAG as realized payment.

<a id="row-18"></a>**row 18** `sheetrow:1nodXUL3ubvOnCgBwTNlZC2KijmVc6uW70Bpi6iN0Oqw:71001302:18`  
Canonical identifier | Entity stable ID plus time-bounded aliases | No multiple parallel graph truths: publish one derived canonical view from source-anchored event store.

<a id="row-19"></a>**row 19** `sheetrow:1nodXUL3ubvOnCgBwTNlZC2KijmVc6uW70Bpi6iN0Oqw:71001302:19`  
Acquisition gate | Lookup → exact existing file → specific CPRA → await response | Reuse 63 prior requests, released URLs, and other public sources before drafting new submissions; no automated filing.

<a id="row-20"></a>**row 20** `sheetrow:1nodXUL3ubvOnCgBwTNlZC2KijmVc6uW70Bpi6iN0Oqw:71001302:20`  
Request economics | Request existing document and export; $0 authorization | Do not demand new analysis. Preserve ability to seek fee breakdown for specialized technical extraction.

<a id="row-21"></a>**row 21** `sheetrow:1nodXUL3ubvOnCgBwTNlZC2KijmVc6uW70Bpi6iN0Oqw:71001302:21`  
Expansion rule | Only expand from public decision/benefit/interest to direct or second-degree controller | Do not indiscriminately expand through social acquaintances or private personal relationships.

<a id="row-22"></a>**row 22** `sheetrow:1nodXUL3ubvOnCgBwTNlZC2KijmVc6uW70Bpi6iN0Oqw:71001302:22`  
Corruption predicate | Separate potential conflict from criminality | Benefit+relationship does not prove quid pro quo. Require independent evidence of improper agreement, concealment, legal violation or comparable conduct.

<a id="row-23"></a>**row 23** `sheetrow:1nodXUL3ubvOnCgBwTNlZC2KijmVc6uW70Bpi6iN0Oqw:71001302:23`  
Query 1 | Who received scarce benefits? | decision where scarcity/materiality high → direct recipients → documented owners, agents, subcontractors

<a id="row-24"></a>**row 24** `sheetrow:1nodXUL3ubvOnCgBwTNlZC2KijmVc6uW70Bpi6iN0Oqw:71001302:24`  
Query 2 | Which entities recur? | entity controlling multiple recipients → distinct decisions → dates → beneficiaries → comparators

<a id="row-25"></a>**row 25** `sheetrow:1nodXUL3ubvOnCgBwTNlZC2KijmVc6uW70Bpi6iN0Oqw:71001302:25`  
Query 3 | Which disclosures overlap? | public donation/interest or payment → same entity/controller → decision chronology, with negative controls

<a id="row-26"></a>**row 26** `sheetrow:1nodXUL3ubvOnCgBwTNlZC2KijmVc6uW70Bpi6iN0Oqw:71001302:26`  
Query 4 | What data would change conclusion? | unknown edge → exact required existing document + custodian + prior request ID

<a id="row-27"></a>**row 27** `sheetrow:1nodXUL3ubvOnCgBwTNlZC2KijmVc6uW70Bpi6iN0Oqw:71001302:27`  
Query 5 | What contradicts the hypothesis? | same official denied beneficiary, was absent/recused, independent procedure or competitor prevailed

<a id="row-28"></a>**row 28** `sheetrow:1nodXUL3ubvOnCgBwTNlZC2KijmVc6uW70Bpi6iN0Oqw:71001302:28`  
Acceptance | A new factual edge or exact unresolved blocker | An index, collection count, task marked done, or map without a sourced answer is not investigative progress

<a id="row-29"></a>**row 29** `sheetrow:1nodXUL3ubvOnCgBwTNlZC2KijmVc6uW70Bpi6iN0Oqw:71001302:29`  
Output | Machine query results with provenance and confidence category | Return names only when documented, relationships with source, alternative explanations, next minimal record acquisition

<a id="row-30"></a>**row 30** `sheetrow:1nodXUL3ubvOnCgBwTNlZC2KijmVc6uW70Bpi6iN0Oqw:71001302:30`  
Status | Planning only | All acquisition rows are CANDIDATE — NOT FILED; do not submit requests without user instruction

