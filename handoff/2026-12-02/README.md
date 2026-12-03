# Handoff from the chat session, 2026-12-02

Files for the Claude Code session that maintains this graph. The same instruction is in the graph as `task:owner-request-reconcile-chat-20261202` (private).

| File | What it is | What to do |
|---|---|---|
| `cpra_template.json` | Canonical records-request template 1.0.0. Rule R1: the requester's mailing address never appears in any template, instance or filed text. | Store as the template of record. Validate every new request against `hard_rules` and `lint_blocklist` before filing. |
| `cpra_registry_delta_2026-12-02.json` | Requests and status changes the register lacks (export revision 3860 stops at County 26-1720): 17 new filings, 50 closures with dates, 46 County and 15 City withdrawals posted 2026-12-02, 7 amendments, the 26-1531 denial text and reconsideration, and 5 emailed requests. | Apply to `public_records_request` objects as dated events. Do not overwrite; add. |
| `napa_source_catalog.json` | 106 data sources for Napa across governance, ethics, campaign finance, land, residential, business, courts, protection, spending, environment, infrastructure, education, media and owner-held records, each marked full, partial or none with the basis. | Load as the canonical source inventory. Update a row's status whenever a capture lands. |

Unfiled request drafts (juxtaposition pairs J1-J12 and an elder-abuse request) are held privately in the graph, not here.
