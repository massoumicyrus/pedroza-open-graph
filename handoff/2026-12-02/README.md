# Handoff from the chat session, 2026-12-02

Files for the Claude Code session that maintains this graph. The same instruction is in the graph as `task:owner-request-reconcile-chat-20261202` (private).

| File | What it is | What to do |
|---|---|---|
| `cpra_template.json` | Canonical records-request template 1.0.0. Rule R1: the requester's mailing address never appears in any template, instance or filed text. | Store as the template of record. Validate every new request against `hard_rules` and `lint_blocklist` before filing. |
| `cpra_registry_delta_2026-12-02.json` | Requests and status changes the register lacks (export revision 3860 stops at County 26-1720): 17 new filings, 50 closures with dates, 46 County and 15 City withdrawals posted 2026-12-02, 7 amendments, the 26-1531 denial text and reconsideration, and 5 emailed requests. | Apply to `public_records_request` objects as dated events. Do not overwrite; add. |
| `napa_source_catalog.json` | 106 data sources for Napa across governance, ethics, campaign finance, land, residential, business, courts, protection, spending, environment, infrastructure, education, media and owner-held records, each marked full, partial or none with the basis. | Load as the canonical source inventory. Update a row's status whenever a capture lands. |

Unfiled request drafts (juxtaposition pairs J1-J12 and an elder-abuse request) are held privately in the graph, not here.

## Update 2026-12-03 05:15 UTC

- `cpra_registry_delta_2026-12-02.json` is now version 2. It adds 33 County (26-1911 to 26-1943) and 8 City (26-758, 26-760 to 26-766) requests filed on the afternoon of Dec 2, the County and City closures of the withdrawn Dec 1 requests, and the four requests below. Wording of the Dec 2 afternoon filings is not captured yet.
- Filed from the chat session under template 1.0.0, through the NextRequest portals with no address fields:
  - Napa County 26-1946 and City of Napa 26-768: pair J4 (settlements involving officials; Gov. Code 910 claims register). Wording in `filed/`.
  - Napa County 26-1945 and City of Napa 26-767: elder-abuse reports and the duties of officials who receive them. Wording is held privately in the graph.
- The graph holds the full register as `document:cpra-request-register-20261203` and the four requests as `request:napa-county:26-1945`, `26-1946`, `request:city-of-napa:26-767`, `26-768`.
