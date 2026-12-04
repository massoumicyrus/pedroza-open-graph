# Handoff from the chat session, 2026-12-04

Everything the chat sessions of 2026-12-02 to 2026-12-04 produced that the graph (export revision 3860) does not hold yet. The earlier files are in [`../2026-12-02/`](../2026-12-02/README.md).

| File | What it is | What to do |
|---|---|---|
| `cpra_register_2026-12-04.json` | Register version 3: all 314 portal requests (Napa County, City of Napa, Town of Yountville) with status, dated events, closure reasons read so far, 10-day determination dates, plus 8 emailed requests, the notices and demand letters, and key deadlines. Supersedes `../2026-12-02/cpra_registry_delta_2026-12-02.json`. | Load as the register of record. |
| `public_records_request.patch.jsonl` | The same register as one `public_records_request` record per line (322 lines). Each line carries `events_add`, `latest_observed_state`, `status_reconciled_at` and any `closure_reason`, `note` or `determination_due`. | Apply to the graph add-only: append `events_add`, set `latest_observed_state` and `status_reconciled_at`, create the record if the id is new. Never overwrite existing events. |
| `filed/` | Wording of requests filed since the last handoff: 26-2002 (Supervisor Pedroza's correspondence with all campaign contributors), 26-2003 (frogs at Walt Ranch and the Vinedos AP parcels; Supervisor Pedroza's participation and recusal), the request about how the County processes these requests (tracking number pending), and the 40 work-order texts the model fleet filed on 2026-12-03. | Attach each text to its request record. |
| `letters/` | The 26-1531 reconsideration (Dec 2) and demand (Dec 4), the two Dec 3 notices that the County must accept emailed requests, and the 26-2003 item 4 follow-up. | Attach to the request or as `correspondence` linked to it. |

## What changed since 2026-12-03

- **New filings.** 26-1952 to 26-1990 and City 26-772 (model fleet, donor and winery work order). 26-2002 and 26-2003 (emailed Dec 3 when the County's form would not submit; opened by the Clerk of the Board on Dec 4).
- **Closures read.** 26-1531 denial (calendar, unsigned; Gov. Code 7922.540(b) not met); 26-1535 and 26-1607 records produced; 26-1606 nothing beyond earlier productions; 26-1913 and 26-1918 duplicates of 26-1923; 26-1915, 26-1917, 26-1920, 26-1924, 26-1925, 26-1937 no records. 26-1915 was described by Public Works as the broader countywide request but was closed after the Airport alone reported no records.
- **Withdrawn requests.** All 14 withdrawn County requests 26-1889 to 26-1904 are now closed.
- **Productions and messages.** Documents released on 26-1525, 26-1537, 26-1546, 26-1812, 26-1923. On 26-1604 the County released two payment spreadsheets and said the remaining 1,280 records will take 42.67 weeks at one hour per week, after another job, with no production date.
- **Older requests.** 73 requests from the Nov 28 portal pull that the v2 delta did not carry are now in the register (26 have closure notices, the rest show none), plus nine closed County requests found in the public portal list.

## Deadlines

| Date | What |
|---|---|
| 2026-12-07 | County answers to the Dec 3 notice: whether the requester's address is restricted, whether the form is fixed, preservation |
| 2026-12-12 | 26-1531 reconsideration and the narrowed calendar requests (W3-03; 26-1824, 1845, 1846, 1847, 1849, 1850) |
| 2026-12-14 | 26-1531 demand letter; first determinations on 26-2002, 26-2003, the request-handling request and about 87 portal filings |

## Held privately, not in this repository

Personal and family records requests (26-1911 to 26-1943 and the Dec 2 emailed request) appear here by number and status only. The elder-abuse request wording and supplements quoting private correspondence are held in the graph as private objects (`request:napa-county:26-1945`, `request:city-of-napa:26-767`). The donor list with its records menu and the calendar writ strategy notes are not published here and are not yet in the graph.

## Gaps

- Wording of 26-1911 to 26-1943 and City 26-758 to 26-766 is not captured; the fleet numbers 26-1952 to 26-1990 are matched to work-order entries by filing order and need a signed-in portal check.
- County numbers 26-1630 to 26-1720 may include more closed, unpublished requests that only the graph register holds.

## Applied to the live graph on 2026-12-04 (revisions 4909-4917)

`document:cpra-request-register-20261204`, `request:napa-county:26-1531` (denial, follow-ups, reconsideration, demand), `request:napa-county:26-2002`, `request:napa-county:26-2003`, `request:napa-county:email-2026-12-04-request-handling`, `request:city-of-napa:26-767` (supplement), `document:donor-winery-request-queue-20261203`, and `task:owner-request-reconcile-chat-20261204`, which asks the maintaining session to apply `public_records_request.patch.jsonl` to the remaining request objects.
