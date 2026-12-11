#!/usr/bin/env python3
"""Write README.md from data/contract.json. Run after tools/export.py."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..')
c = json.load(open(os.path.join(ROOT, 'data', 'contract.json')))
REPO = 'massoumicyrus/pedroza-open-graph'
RAW = 'https://raw.githubusercontent.com/%s/main/' % REPO
REL = 'https://github.com/%s/releases/latest/download/pedroza.sqlite.gz' % REPO
p = c['published']
types = sorted(c['types'].items(), key=lambda kv: (-kv[1]['count'], kv[0]))
rels = sorted(c['relations'].items(), key=lambda kv: (-kv[1], kv[0]))

L = []
w = L.append
w('# Pedroza / Napa public graph')
w('')
w('This repository is a complete, plain-text copy of the public part of the Pedroza / Napa graph: '
  'every public object, every relationship between public objects, and every identity alias, as published '
  'by miscsubjects.com. The graph maps the official decisions of Alfredo Pedroza (Napa County Board of '
  'Supervisors) and the people, companies, contributions, contracts, licenses, parcels, public-records '
  'requests and agency releases around them. Each record carries the source it came from.')
w('')
w('**Not technical? Read [GUIDE.md](GUIDE.md) first.** It explains in plain language what this is, what it can '
  'find and how to use it.')
w('')
w('The same data comes in three forms. Use whichever suits you:')
w('')
w('1. **[graph/](graph/README.md)**: one Markdown page and one JSON file per object, linked to each other. Click '
  'through it on GitHub like a wiki; programs fetch the same files as a read-only web API.')
w('2. **One JSON file** with everything, which explains itself at the top: '
  'https://github.com/%s/releases/latest/download/pedroza-graph.json.gz' % REPO)
w('3. **[data/](data/)**: one line per record, one file per type, for search tools, spreadsheets and databases; plus '
  'a SQLite database in the release.')
w('')
w('No account, key or password is needed to read or query anything here. Everything below works with the '
  'files in this repository alone. The website is not required.')
w('')
w('## 1. Version of this copy')
w('')
w('| Field | Value |')
w('|---|---|')
w('| Dataset revision (frozen partitions) | `%s` |' % c['dataset_revision'])
w('| Live revision (edits on top) | `%s` |' % c['live_revision'])
w('| Store head written at | `%s` |' % c['store_head_created_at'])
w('| Public objects | %s |' % format(p['objects'], ','))
w('| Public relationships (edges) | %s |' % format(p['edges'], ','))
w('| Identity aliases | %s |' % format(p['aliases'], ','))
w('| Objects withheld (marked private, or deleted) | %s |' % format(c['withheld_from_public']['private_or_deleted_objects'], ','))
w('| Root object | `ENT-PERSON-PEDROZA` (Alfredo Pedroza) |')
w('')
w('Each change to the graph produces a new commit. `git log` is the history of the graph. '
  '`MANIFEST.sha256` lists the SHA-256 of every data file in this commit.')
w('')
w('## 2. How to get it')
w('')
w('Any one of these:')
w('')
w('```')
w('git clone https://github.com/%s.git' % REPO)
w('```')
w('')
w('- Zip of everything: https://github.com/%s/archive/refs/heads/main.zip' % REPO)
w('- One file, as plain text: `%s<path>` (for example `%sdata/objects/hypothesis.jsonl`)' % (RAW, RAW))
w('- The same data as one SQLite database: %s' % REL)
w('')
w('## 3. How to read it')
w('')
w('Every data file is UTF-8 text. `.jsonl` files hold one JSON record per line. `index.tsv` is a tab-separated '
  'list of every object (id, type, name). Open any of them in a text editor, or search them:')
w('')
w('```')
w('# every object whose name mentions Walt Ranch')
w('grep -i "walt ranch" data/index.tsv')
w('')
w('# the full record of one object')
w('grep -h \'"id":"ENT-PERSON-PEDROZA"\' data/objects/*.jsonl')
w('')
w('# every relationship that starts or ends at that object')
w('grep -h \'"ENT-PERSON-PEDROZA"\' data/edges.*.jsonl')
w('')
w('# pretty-print a whole type')
w('jq . data/objects/hypothesis.jsonl')
w('```')
w('')
w('## 4. How to query it')
w('')
w('SQLite (download the database from the link in section 2, then `gunzip pedroza.sqlite.gz`):')
w('')
w('```')
w('sqlite3 pedroza.sqlite')
w('-- tables: objects(id, type, name, json), edges(id, "from", relation, "to", json), aliases(alias_id, canonical_id)')
w('select type, count(*) from objects group by type order by 2 desc;')
w('select relation, "to" from edges where "from" = \'ENT-PERSON-PEDROZA\';')
w('select id, json_extract(json, \'$.props.statement\') from objects where type = \'hypothesis\';')
w('```')
w('')
w('DuckDB, straight from GitHub with nothing downloaded first:')
w('')
w('```')
w("select * from read_json_auto('%sdata/objects/decision.jsonl') limit 20;" % RAW)
w("select relation, count(*) from read_json_auto('%sdata/edges.part-001.jsonl') group by 1 order by 2 desc;" % RAW)
w('```')
w('')
w('Python, with nothing installed:')
w('')
w('```')
w('import json, glob')
w('objs = {}')
w("for f in glob.glob('data/objects/*.jsonl'):")
w('    for line in open(f):')
w('        o = json.loads(line); objs[o["id"]] = o')
w("edges = [json.loads(l) for f in sorted(glob.glob('data/edges.*.jsonl')) for l in open(f)]")
w('```')
w('')
w('## 5. Files')
w('')
w('| Path | Contents |')
w('|---|---|')
w('| `data/objects/<type>.jsonl` | Every public object of that type, one per line, sorted by id. Large types are split into `<type>.part-NNN.jsonl` files of at most 45 MB. |')
w('| `data/edges.part-NNN.jsonl` | Every public relationship, one per line. |')
w('| `data/aliases.jsonl` | Other ids that name the same thing as a canonical object, with the evidence for the match. |')
w('| `data/index.tsv` | One line per object: id, type, name. |')
w('| `data/contract.json` | Counts per type and relation, file list, and the graph\'s own coverage and verification statements. |')
w('| `MANIFEST.sha256` | SHA-256 of every file under `data/`. Check with `shasum -a 256 -c MANIFEST.sha256`. |')
w('| `tools/export.py` | The program that produced `data/` from the build\'s store. |')
w('| `graph/` | The same objects as linked Markdown + JSON pages; see graph/README.md. |')
w('| `GUIDE.md` | Plain-language guide. |')
w('| `CONTRACTS.md` | 44 REST calls, least to most complex, each with the exact request and its live reply; contracts/sheet.gs runs them from a Google Sheet |')
w('| `sources/` | Copies of records agencies released for the graph\'s records requests (Form 700s, the FPPC advice chain, the Walt Ranch grant file, a Cal-Access extract). Each is the `public_copy` of a `doc:<sha256>` object; check with `cd sources && shasum -a 256 -c SHA256SUMS`. See sources/README.md. |')
w('| `tools/tree.py`, `tools/blob.py` | Programs that write `graph/` and the single JSON file. |')
w('| `tools/readme.py` | The program that wrote this README from `data/contract.json`. |')
w('')
w('## 6. Record shapes')
w('')
w('**Object.** Always has `id` and `type`. Usually `name`, `visibility` (always `public` here), and some of: '
  '`text` (a statement), `quote` (exact source words), `src` or `source_ids` (where it came from), `provenance` '
  '(list of `{source_id, locator, evidence}`), `evidence_status`, `observed_at`, `created_at`, `history` '
  '(edits, with the reason and the hash of the version before; the earlier full copies are not published). '
  'Other fields depend on the type.')
w('')
w('**Edge.** `{id, from, relation, to, evidence_status, provenance}`. `from` and `to` are object ids. '
  'Every `from` and `to` in this copy is an object in `data/objects/`.')
w('')
w('**Alias.** `{alias_id, canonical_id, identity_evidence}`. When a source used a different id or spelling for '
  'something already in the graph, the source id is kept here and points to the one canonical object. '
  'Names are never merged on spelling alone; `identity_evidence` states the basis.')
w('')
w('**`fact:` ids** are the first 16 hex characters of SHA-256(source URL + exact quote). The same quote from the '
  'same source always has the same id.')
w('')
w('**`evidence_status`** says how strongly a record is supported. Common values: `verified_primary_source` '
  '(checked against the original public document), `source_record` / `source_reported` (copied as the source '
  'states it, not independently checked), `owner_submitted` (entered by the graph\'s maintainer, with its '
  'evidence link). Read it before relying on a record.')
w('')
w('## 7. What the graph claims and does not claim')
w('')
w('- `hypothesis` objects (%d) are open questions, not findings. Each of three investigative paths has three '
  'alternative readings (`conflict`, `disclosed-interest`, `ordinary-course`), stored in `props.statement`. They are '
  'competing explanations, not exclusive ones: more than one can be partly true. The graph does not say which is true.'
  % c['types'].get('hypothesis', {}).get('count', 0))
w('- `pattern` objects (%d) describe a measured arrangement in the records (for example contributions at exactly '
  'the county limit). They state their own explanation and limits.' % c['types'].get('pattern', {}).get('count', 0))
w('- Most objects are evidence plumbing, not real-world things: `source_observation` (a row or record read from a '
  'source), `source_value` (the cell values of a row) and `fact` (one sourced statement) are about 86%% of all objects.' % ())
w('- Types are the labels the sources used and are not merged: `organization`, `org`, `company` and `business` overlap, '
  'as do several place/project labels. Search across them.')
w('- Historical source assertions are kept with their source; they are not re-verified by being here.')
w('- Objects marked private by the maintainer, and deleted objects, are not in this copy. An edge appears only '
  'when both of its ends are public.')
w('')
w('Coverage the graph itself states it cannot prove (from `data/contract.json`, `coverage.unresolved`):')
w('')
for u in (c.get('coverage') or {}).get('unresolved', []):
    w('- `%s` (%s): %s' % (u['id'], u.get('type', ''), u['description']))
w('')
w('## 8. Where to start')
w('')
w('- `ENT-PERSON-PEDROZA` in `data/objects/person.jsonl`, then its edges.')
w('- `data/objects/hypothesis.jsonl` and `data/objects/pattern.jsonl`: the questions the graph is built to answer.')
w('- `data/objects/decision.jsonl` and `data/objects/matter.jsonl`: board decisions and the countywide decision list; '
  'vote edges are `vote_aye`, `moved_by`, `seconded_by`, `voted_aye_on`, `decided_by_board_incl`.')
w('- `data/objects/donor.jsonl`, `committee.jsonl`, edges `contributed_to` / `donated_to`: campaign money.')
w('- `data/objects/public_records_request.jsonl`, `agency_release_notice.jsonl`, `released_agency_document.jsonl`, '
  '`agency_production.jsonl`: what was asked of agencies and what they returned.')
w('- `source_content` objects hold retained source documents; `value.data` is base64 and `value.media_type` '
  'says what it decodes to.')
w('')
w('## 9. The live graph (optional)')
w('')
w('The same graph is served, read-only and without credentials, at miscsubjects.com. It may be rate-limited '
  '(HTTP 429) when busy; this repository is the copy that does not depend on that server.')
w('')
w('```')
w('GET https://miscsubjects.com/graph/pedroza.json                       counts, vocabulary, rules')
w('GET https://miscsubjects.com/graph/object.json?id=<url-encoded id>    one object')
w('GET https://miscsubjects.com/graph/query.json?q=<url-encoded JSON>    query: {"graph":"pedroza","type":..,"q":..,"where":..,"limit":1-200,"offset":..}')
w('POST https://miscsubjects.com/api/graph/walk                          {"id":..,"depth":0-20,"direction":"in|out|both","limit":<=200}')
w('GET https://miscsubjects.com/graph/pedroza.txt?view=all               the whole public graph as one text file')
w('GET https://miscsubjects.com/graph/canvas?root=ENT-PERSON-PEDROZA     visual browser')
w('```')
w('')
w('## 10. How this copy is updated')
w('')
w('New records and agency releases are added to the graph at miscsubjects.com; then `tools/export.py` downloads the '
  'store, applies the public rule (section 7), rewrites `data/`, `MANIFEST.sha256` and this README, and the result '
  'is committed here and the SQLite file attached to a new release. Only the maintainer can write to the graph; '
  'readers never need a key.')
w('')
w('## 11. Counts')
w('')
w('Objects by type (%d types):' % len(types))
w('')
w('| Type | Objects | File(s) |')
w('|---|---:|---|')
for t, v in types:
    w('| `%s` | %s | %s |' % (t, format(v['count'], ','), ', '.join('`%s`' % f for f in v['files'])))
w('')
w('Relationships by relation (%d relations; those with 10 or more shown, all are in `data/contract.json`):' % len(rels))
w('')
w('| Relation | Edges |')
w('|---|---:|')
for r, n in rels:
    if n >= 10: w('| `%s` | %s |' % (r.replace('|', '\\|'), format(n, ',')))
w('')
w('## 12. Complaints')
w('')
w('Unsigned drafts of two complaints to the Fair Political Practices Commission, published December 5, 2026 before filing, are in [`complaints/2026-12-05/`](complaints/2026-12-05/). The live pages are https://miscsubjects.com/a/pedroza-fppc-complaint-draft and https://miscsubjects.com/a/murray-fppc-complaint-draft. Statements marked "on information and belief" are allegations; nothing there is an agency finding.')
w('')
w('## 13. License and use')
w('')
w('The records are public records and published sources, organised by the maintainer. Use, quote and republish '
  'them freely; cite the record id and its `src` / `provenance` so others can check the original.')
open(os.path.join(ROOT, 'README.md'), 'w').write('\n'.join(L) + '\n')
print('README.md', len(L), 'lines')
