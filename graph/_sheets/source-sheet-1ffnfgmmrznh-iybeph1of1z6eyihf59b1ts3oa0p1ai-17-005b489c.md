# Sheet rows: Additional Tasks

`source:sheet:1FfnFgmmRznh-IYbePH1oF1Z6eYihf59B1TS3Oa0P1aI:1733895592` · 20 rows · [JSON](source-sheet-1ffnfgmmrznh-iybeph1of1z6eyihf59b1ts3oa0p1ai-17-005b489c.json)

Source object: [Additional Tasks](../sheet_tab/source-sheet-1ffnfgmmrznh-iybeph1of1z6eyihf59b1ts3oa0p1ai-17-005b489c.md)

<a id="row-1"></a>**row 1** `sheetrow:1FfnFgmmRznh-IYbePH1oF1Z6eYihf59B1TS3Oa0P1aI:1733895592:1`  
ADDITIONAL TASKS — Recursive Evidence Graph Expansion (Building on Existing TASK QUEUE)

<a id="row-3"></a>**row 3** `sheetrow:1FfnFgmmRznh-IYbePH1oF1Z6eYihf59B1TS3Oa0P1aI:1733895592:3`  
These tasks extend the existing TASK QUEUE and the recursive framework. Focus is on surfaces and reverse paths not yet fully covered, plus identity resolution and multi-hop discovery.

<a id="row-6"></a>**row 6** `sheetrow:1FfnFgmmRznh-IYbePH1oF1Z6eYihf59B1TS3Oa0P1aI:1733895592:6`  
Task ID | Function / Network | Investigative Question / Scope | Priority Surfaces & Sources | Expected Graph Output | Expansion Rule | Status

<a id="row-7"></a>**row 7** `sheetrow:1FfnFgmmRznh-IYbePH1oF1Z6eYihf59B1TS3Oa0P1aI:1733895592:7`  
AT-01 | Identity Resolution Layer | Build canonical identity map for every person and entity across all sources (aliases, middle names, LLCs vs individuals, shared addresses). Flag collisions. | All filings, SOS, news, Form 700, subpoena lists | Stable ID table with alias and disambiguation edges | Every ambiguous name becomes a resolution task | Open

<a id="row-8"></a>**row 8** `sheetrow:1FfnFgmmRznh-IYbePH1oF1Z6eYihf59B1TS3Oa0P1aI:1733895592:8`  
AT-02 | Shared Address & Agent Mapping | Extract every mailing address, agent for service, and registered agent. Cluster entities that share them. Test for non-obvious control links. | SOS, recorder, assessor, campaign filings | Address clusters and shared-agent edges | Every shared address expands to all entities using it | Open

<a id="row-9"></a>**row 9** `sheetrow:1FfnFgmmRznh-IYbePH1oF1Z6eYihf59B1TS3Oa0P1aI:1733895592:9`  
AT-03 | UCC and Security Interest Sweep | Search public UCC filings for financing statements involving Vinedos, Circle R, Poppy Bank, waste entities, airport operators, and major donors. | CA UCC search, recorder | Security interest nodes and secured party links | Every secured party becomes a first-degree root | Open

<a id="row-10"></a>**row 10** `sheetrow:1FfnFgmmRznh-IYbePH1oF1Z6eYihf59B1TS3Oa0P1aI:1733895592:10`  
AT-04 | Nonprofit and Grant Crosswalk | Map all county appropriations, grants, and contracts to nonprofits (OLE Health and others). Identify board overlaps with officials or donors. | County budgets, nonprofit 990s, Form 700 | Grant → nonprofit → board/officer → official edges | Every board member and related org expands | Open

<a id="row-11"></a>**row 11** `sheetrow:1FfnFgmmRznh-IYbePH1oF1Z6eYihf59B1TS3Oa0P1aI:1733895592:11`  
AT-05 | Staff and Consultant Network | Identify county staff, consultants, and lobbyists who appear in packets or as donors. Map their other clients and prior/subsequent roles. | Meeting packets, Form 700, campaign expenditures | Consultant and staff influence nodes | Every named consultant expands to other clients | Open

<a id="row-12"></a>**row 12** `sheetrow:1FfnFgmmRznh-IYbePH1oF1Z6eYihf59B1TS3Oa0P1aI:1733895592:12`  
AT-06 | Timeline Alignment Engine | Build dense chronological overlay of contributions, corporate filings, instrument recordings, votes, and subpoena dates. Flag tight temporal clusters. | All dated records | Temporal proximity edges with day-level precision | Any cluster within 90 days of a decision gets reverse-path review | Open

<a id="row-13"></a>**row 13** `sheetrow:1FfnFgmmRznh-IYbePH1oF1Z6eYihf59B1TS3Oa0P1aI:1733895592:13`  
AT-07 | Competing Explanations Log | For every material path (Vinedos financing, waste franchise, airport lease), document ordinary-course, disclosed-interest, and conflict hypotheses with supporting/contrary evidence. | All prior outputs | Explicit alternative-explanation nodes attached to each path | Cross-examiner must score each hypothesis | Open

<a id="row-14"></a>**row 14** `sheetrow:1FfnFgmmRznh-IYbePH1oF1Z6eYihf59B1TS3Oa0P1aI:1733895592:14`  
AT-08 | Post-2025 Activity Deep Dive | Full public scan of Pedroza, family, and top donors for new LLCs, property, consulting, employment, or board roles after January 2025. | SOS, news, property, LinkedIn, Form 700 if any | Current activity graph with reverse links to prior decisions | Any new entity is treated as a potential reverse root | Open

<a id="row-15"></a>**row 15** `sheetrow:1FfnFgmmRznh-IYbePH1oF1Z6eYihf59B1TS3Oa0P1aI:1733895592:15`  
AT-09 | Subpoena Instrument Recovery | Locate or request public versions of the actual DOJ subpoenas (Public Works, UVWMA, airport, Farm Bureau) and index every named item with source. | County public records, newsroom, court notices | Complete named-item inventory with instrument provenance | Each newly confirmed name expands immediately | Open

<a id="row-16"></a>**row 16** `sheetrow:1FfnFgmmRznh-IYbePH1oF1Z6eYihf59B1TS3Oa0P1aI:1733895592:16`  
AT-10 | Parcel and Title Chain Completion | Finish 2015 and earlier title chains for all six Vinedos parcels plus any other family-linked properties. Include prior owners and transfers. | Napa recorder, assessor short reports | Full historical title graph | Every prior owner or lender expands one degree | Open

<a id="row-17"></a>**row 17** `sheetrow:1FfnFgmmRznh-IYbePH1oF1Z6eYihf59B1TS3Oa0P1aI:1733895592:17`  
AT-11 | Campaign Expenditure Side | Map all expenditures (consultants, events, mail, legal) from both committees. Identify recipients who later appear as beneficiaries or contractors. | Form 460 expenditures, Cal-Access | Expenditure → recipient → later benefit edges | Every major expenditure recipient expands | Open

<a id="row-18"></a>**row 18** `sheetrow:1FfnFgmmRznh-IYbePH1oF1Z6eYihf59B1TS3Oa0P1aI:1733895592:18`  
AT-12 | Related Official and Colleague Graph | Map other Napa officials (current and former) who voted with Pedroza on high-value items or share donors. Look for parallel patterns. | Meeting minutes, Form 700 portal, donor records | Colleague co-vote and shared-donor edges | Any co-voting official with overlapping donors expands | Open

<a id="row-19"></a>**row 19** `sheetrow:1FfnFgmmRznh-IYbePH1oF1Z6eYihf59B1TS3Oa0P1aI:1733895592:19`  
AT-13 | Media and Public Statement Archive | Collect all public statements, social media (professional), and archived pages by Pedroza and key counterparts on the matters under investigation. | News, X/Twitter archives, official sites, Wayback | Statement nodes timestamped and linked to events | Statements that name entities trigger expansion | Open

<a id="row-20"></a>**row 20** `sheetrow:1FfnFgmmRznh-IYbePH1oF1Z6eYihf59B1TS3Oa0P1aI:1733895592:20`  
AT-14 | Graph Query Coverage Audit | Maintain a living list of which paths have been fully expanded vs. still open. Flag high-value gaps for the orchestrator. | All task outputs | Coverage dashboard and priority queue | Orchestrator uses this to assign next work | Open

<a id="row-21"></a>**row 21** `sheetrow:1FfnFgmmRznh-IYbePH1oF1Z6eYihf59B1TS3Oa0P1aI:1733895592:21`  
AT-15 | OLE Health Entity Disaggregation | Separate OLE Health’s legal entities, real-estate financing, major contractors, and any disclosed official relationships. Test for individual vs organizational benefit. | 990s, county contracts, Form 700, property records | Disaggregated nonprofit graph with benefit type tags | Every related entity and disclosed party expands | Open

<a id="row-23"></a>**row 23** `sheetrow:1FfnFgmmRznh-IYbePH1oF1Z6eYihf59B1TS3Oa0P1aI:1733895592:23`  
INTEGRATION NOTES

<a id="row-24"></a>**row 24** `sheetrow:1FfnFgmmRznh-IYbePH1oF1Z6eYihf59B1TS3Oa0P1aI:1733895592:24`  
These AT- tasks are designed to sit alongside the existing TASK QUEUE (T001+) and the earlier function-based tasks. Highest immediate value: AT-01 identity resolution, AT-02 shared address/agent, AT-06 timeline alignment, AT-09 subpoena instrument recovery, and AT-08 post-2025 activity. All remain public-source only.

