#!/usr/bin/env python3
"""Source of contracts/contracts.json: every REST call for the Pedroza graph and the site's articles,
ordered from least to most complex. Run tools/run_contracts.py to execute them live and record the replies."""
import json, os, urllib.parse as up
S = 'https://miscsubjects.com'
RAW = 'https://raw.githubusercontent.com/massoumicyrus/pedroza-open-graph/main/'
GH = 'https://api.github.com/repos/massoumicyrus/pedroza-open-graph'
P = 'ENT-PERSON-PEDROZA'
J = {'content-type': 'application/json'}
K = {'x-terminal-key': '{{KEY}}'}
KJ = {**K, **J}
q = lambda o: S + '/graph/query.json?q=' + up.quote(json.dumps(o, separators=(',', ':')))
DEMO_TASK = 'task:rest-contract-demo-2026-12-02'
SLUG = 'pedroza-graph-rest-contracts'
DEL = 'rest-contract-delete-demo-2026-12-02'

LEVELS = {
 1: 'Read a file. No key, no server: GitHub serves the published copy. Never goes down with the site.',
 2: 'Read one thing from the live site by its address. No key.',
 3: 'Search: send a question as JSON, get matching objects. No key.',
 4: 'Follow links, filter, page through results, chain one answer into the next call. No key.',
 5: 'Change the graph. Owner key required; every change to an existing object must send the hash you last read (If-Match).',
 6: 'Write, change, publish and delete articles on miscsubjects.com. Owner key required; same hash rule.',
}

C = []
def c(level, title, method, url, returns, headers=None, body=None, writes=None, expect=None):
    C.append({'n': len(C) + 1, 'level': level, 'title': title, 'method': method, 'url': url,
              'headers': headers or {}, 'body': body, 'returns': returns,
              'writes': writes or 'nothing', 'expect_status': expect or (201 if method == 'POST' and writes and 'creates' in writes else 200)})

# ---- level 1: files on GitHub
c(1, 'Plain-language guide', 'GET', RAW + 'GUIDE.md', 'Markdown text written for non-programmers: what the graph is, what it can find, how to use it.')
c(1, 'Machine contract of the published copy', 'GET', RAW + 'data/contract.json', 'JSON: version, counts per type and relation, the list of files, what is unresolved.')
c(1, 'Find the file for any id (step 1 of 2)', 'GET', RAW + 'graph/_lookup/{{sha2:%s}}.json' % P,
  'JSON map {id: path}. The file name is the first 2 hex characters of sha256(id). Here sha256("ENT-PERSON-PEDROZA") starts with "{{sha2:%s}}".' % P)
c(1, 'Read one object with all its links (step 2 of 2)', 'GET', RAW + 'graph/person/de/ent-person-pedroza-ded5664a.json',
  'JSON: the object record, plus "out" and "in": every linked object grouped by relation, each with its id, name and file.')
c(1, 'List every published version', 'GET', GH + '/releases', 'JSON array of releases; each lists downloadable files (pedroza-graph.json.gz = everything in one file, pedroza.sqlite.gz = a database).')
# ---- level 2: live site, one address
c(2, 'The live self-describing contract', 'GET', S + '/graph/pedroza.json', 'JSON describing the whole live graph: counts, every operation (method, path, body), vocabulary, evidence rules, examples. A cold reader starts here.')
c(2, 'One object by id', 'GET', S + '/graph/object.json?id=' + up.quote(P), 'JSON: the object, its neighbours (one step), its hash, and links to its page and canvas.')
c(2, 'The whole contract as plain text', 'GET', S + '/graph/pedroza.txt?view=contract', 'Plain text: the complete execution contract, readable without any JSON tool. Other views: all, facts, requests, reconciliation.')
c(2, 'A published article as JSON', 'GET', S + '/a/pedroza-protocol.json', 'JSON: the whole article object (title, facts, body, sources with quotes and hashes).')
c(2, 'Schema of an article', 'GET', S + '/schemas/jarticle.json', 'JSON Schema: every field an article may have.')
# ---- level 3: search
c(3, 'Search by words', 'GET', q({'graph': 'pedroza', 'q': 'Walt Ranch', 'limit': 5}), 'JSON {total, returned, items, next}: objects whose text matches, best first.')
c(3, 'Every object of one type', 'POST', S + '/api/jarticles/query', 'JSON {results, next}: all 9 hypothesis objects with their statements (in items).',
  J, {'graph': 'pedroza', 'type': 'hypothesis', 'limit': 20})
c(3, 'Filter on a field', 'POST', S + '/api/jarticles/query', 'JSON: public-records requests whose latest state mentions clarification.',
  J, {'graph': 'pedroza', 'type': 'public_records_request', 'where': {'latest_observed_state': {'contains': 'clarification'}}, 'limit': 20})
c(3, 'Objects linked by one relation', 'POST', S + '/api/jarticles/query', 'JSON: every object Pedroza links to with relation voted_aye_on (his recorded aye votes).',
  J, {'graph': 'pedroza', 'related': {'predicate': 'voted_aye_on', 'from': P}, 'limit': 5})
c(3, 'Choose which fields come back', 'POST', S + '/api/jarticles/query', 'JSON: only id, name and type for each pattern object.',
  J, {'graph': 'pedroza', 'type': 'pattern', 'select': ['id', 'name', 'type'], 'limit': 20})
# ---- level 4: walk, page, chain
c(4, 'Walk outward from one object', 'POST', S + '/api/graph/walk', 'JSON {nodes, edges, next}: everything within 2 steps of Pedroza, limited to politics and work links.',
  J, {'id': P, 'depth': 2, 'include': 'politician,work', 'limit': 25})
c(4, 'Walk both directions, with evidence', 'POST', S + '/api/graph/walk', 'JSON: one records request, its correspondence and released documents, with the source edges.',
  J, {'id': 'request:napa-county:26-1578', 'depth': 1, 'direction': 'both', 'include_evidence': True, 'limit': 25})
c(4, 'First page of a long list', 'POST', S + '/api/jarticles/query', 'JSON: 3 decisions and "next", the exact body to send for the next page. next = null means done.',
  J, {'graph': 'pedroza', 'type': 'decision', 'select': ['id', 'name'], 'limit': 3})
c(4, 'Next page (chained from the row above)', 'POST', S + '/api/jarticles/query', 'JSON: the following 3 decisions. The body is the previous reply\'s "next", sent unchanged.',
  J, '{{row:18.next}}')
c(4, 'Read an id found by a search (chained)', 'GET', S + '/graph/object.json?id={{row:12.items.0.id|url}}', 'JSON: the first hypothesis from row 12, opened in full.')
# ---- level 5: owner writes to the graph
c(5, 'A write without the key is refused', 'POST', S + '/api/graph/objects', 'JSON {ok:false, error}. Status 401. Nothing is written.',
  J, {'id': DEMO_TASK, 'type': 'task'}, expect=401)
c(5, 'Create a private object', 'POST', S + '/api/graph/objects', 'JSON with the new object. Status 201. visibility defaults to private if omitted; send "public" to publish.',
  KJ, {'id': DEMO_TASK, 'type': 'task', 'title': 'REST contract demonstration', 'spec': 'Shows create, read, edit, transition and delete over REST. Private; never published.', 'state': 'open', 'visibility': 'private'},
  writes='creates one private task object')
c(5, 'Creating the same id again is refused', 'POST', S + '/api/graph/objects', 'JSON error. Status 409: the id exists.',
  KJ, {'id': DEMO_TASK, 'type': 'task', 'title': 'duplicate', 'spec': 'x', 'state': 'open'}, writes='nothing (refused)', expect=409)
c(5, 'Read it with the key, to get its hash', 'GET', S + '/api/graph/objects/' + up.quote(DEMO_TASK, safe=''), 'JSON {object}. object.hash is what every later change must send as If-Match.', K)
c(5, 'Edit a field', 'PATCH', S + '/api/graph/objects/' + up.quote(DEMO_TASK, safe=''), 'JSON with the edited object. The edit, its reason and the previous hash are added to history.',
  {**KJ, 'if-match': '{{row:24.object.hash}}'}, {'set': {'spec': 'Edited over REST with If-Match.'}, 'reason': 'Demonstrate a conditional edit'}, writes='edits the private task')
c(5, 'Edit with an old hash is refused', 'PATCH', S + '/api/graph/objects/' + up.quote(DEMO_TASK, safe=''), 'JSON error. Status 412: someone changed it since you read it. Read again, then resend.',
  {**KJ, 'if-match': '{{row:24.object.hash}}'}, {'set': {'spec': 'stale'}, 'reason': 'stale hash'}, writes='nothing (refused)', expect=412)
c(5, 'Read again for the current hash', 'GET', S + '/api/graph/objects/' + up.quote(DEMO_TASK, safe=''), 'JSON {object} with the new hash.', K)
c(5, 'Move a task to its next state', 'POST', S + '/api/graph/tasks/' + up.quote(DEMO_TASK, safe=''), 'JSON: the task, now taken by the named worker. Allowed moves: take, release, complete (needs evidence), reopen.',
  {**KJ, 'if-match': '{{row:27.object.hash}}'}, {'action': 'take', 'worker': 'rest-contract-demo'}, writes='changes the task state open -> taken')
c(5, 'Read again for the current hash', 'GET', S + '/api/graph/objects/' + up.quote(DEMO_TASK, safe=''), 'JSON {object} with the new hash.', K)
c(5, 'Delete (tombstone)', 'DELETE', S + '/api/graph/objects/' + up.quote(DEMO_TASK, safe=''), 'JSON. The object disappears from every reader; its history is kept.',
  {**K, 'if-match': '{{row:29.object.hash}}'}, writes='tombstones the private task')
# ---- level 6: articles
c(6, 'Article writes without the key are refused', 'POST', S + '/api/jarticles', 'JSON {error}. Status 401.', J, {'slug': SLUG, 'title': 'x'}, expect=401)
ART = {'slug': SLUG, 'title': 'The Pedroza graph over REST: every call, with its reply', 'kind': 'procedure', 'status': 'draft',
       'summary': 'How to read, search, walk and change the Pedroza / Napa graph with plain HTTP calls, from a browser, curl or a Google Sheet. No programming needed.',
       'tags': ['pedroza', 'napa', 'graph', 'rest', 'api'],
       'facts': {'contract_json': S + '/graph/pedroza.json', 'contract_text': S + '/graph/pedroza.txt?view=contract',
                 'durable_copy': 'https://github.com/massoumicyrus/pedroza-open-graph', 'all_calls_with_replies': 'https://github.com/massoumicyrus/pedroza-open-graph/blob/main/CONTRACTS.md',
                 'read_key_needed': False, 'write_key_needed': True},
       'card_fields': ['contract_json', 'durable_copy'],
       'body': ['The graph answers plain HTTP calls. Reading needs no account and no key. Changing it needs the owner key and the hash of the version you read.',
                '## Start here\n\n`GET ' + S + '/graph/pedroza.json` returns a JSON document that lists every operation, its method, path and body, and the vocabulary of types and relations.',
                {'type': 'json', 'ref': '#facts', 'title': 'Where everything is'}],
       'sources': [{'url': RAW + 'GUIDE.md', 'title': 'Pedroza open graph: guide', 'publisher': 'GitHub: massoumicyrus/pedroza-open-graph', 'source_type': 'dataset', 'quote': "You don't need an account or a password."}]}
c(6, 'Create an article (draft)', 'POST', S + '/api/jarticles', 'JSON: the saved article with its hash and version. Status 201. Status 409 if the slug exists.', KJ, ART, writes='creates article ' + SLUG + ' as draft')
c(6, 'Read it whole, with its hash', 'GET', S + '/api/jarticles/' + SLUG, 'JSON {record, hash, validation, links, page, calls}. hash is the If-Match for the next change.', K)
c(6, 'Add a paragraph', 'PATCH', S + '/api/jarticles/' + SLUG, 'JSON {changed, ops, hash, version, page}. Ops: set, merge, delete, append, insert, move.',
  {**KJ, 'if-match': '{{row:33.hash}}'},
  {'ops': [{'op': 'append', 'path': 'body', 'value': '## Every call\n\nEach call, from the simplest file read to publishing an article, is listed with its exact request and the reply it returned in [CONTRACTS.md](https://github.com/massoumicyrus/pedroza-open-graph/blob/main/CONTRACTS.md). Calls are grouped in six levels; levels 1–4 need no key.'}]},
  writes='edits the draft')
c(6, 'Change with an old hash is refused', 'PATCH', S + '/api/jarticles/' + SLUG, 'JSON {error, hash}. Status 412. The reply carries the current hash.',
  {**KJ, 'if-match': '{{row:33.hash}}'}, {'ops': [{'op': 'set', 'path': 'title', 'value': 'stale'}]}, writes='nothing (refused)', expect=412)
c(6, 'Read one piece', 'GET', S + '/api/jarticles/' + SLUG + '/at?path=facts.contract_json', 'JSON {value, piece_hash, hash}: one field only.', K)
c(6, 'Check every source quote', 'POST', S + '/api/jarticles/' + SLUG + '/verify', 'JSON: each source fetched; quote_found true/false and snapshot_sha256 stored.', KJ, {}, writes='stores source snapshots on the article')
c(6, 'Read again for the current hash', 'GET', S + '/api/jarticles/' + SLUG, 'JSON with the hash after verify.', K)
c(6, 'Publish', 'PATCH', S + '/api/jarticles/' + SLUG, 'JSON {changed, hash, page}. The page is now public.',
  {**KJ, 'if-match': '{{row:38.hash}}'}, {'ops': [{'op': 'set', 'path': 'status', 'value': 'published'}]}, writes='publishes the article')
c(6, 'Anyone reads the published article as JSON', 'GET', S + '/a/' + SLUG + '.json', 'JSON: the published article. No key.')
c(6, 'Anyone reads the published page', 'GET', S + '/a/' + SLUG, 'HTML page.')
c(6, 'Create a throwaway draft (for the delete call)', 'POST', S + '/api/jarticles', 'JSON, status 201.', KJ,
  {'slug': DEL, 'title': 'Delete demonstration', 'kind': 'note', 'status': 'draft', 'summary': 'Created only to show the delete call.', 'body': 'Created only to show the delete call.'}, writes='creates draft ' + DEL)
c(6, 'Read its hash', 'GET', S + '/api/jarticles/' + DEL, 'JSON with hash.', K)
c(6, 'Delete an article', 'DELETE', S + '/api/jarticles/' + DEL, 'JSON {deleted, last}: the article is gone; last is its final content.', {**K, 'if-match': '{{row:43.hash}}'}, writes='deletes draft ' + DEL)

out = {'about': 'Every REST call for the Pedroza / Napa graph and for articles on miscsubjects.com, from least to most complex. '
       'Each call lists method, url, headers and body exactly as sent. {{KEY}} = the owner key (never published; levels 1-4 do not use it). '
       '{{row:N.path}} = take that value from the reply of call N. {{sha2:ID}} = first 2 hex of sha256(ID).',
       'levels': LEVELS, 'calls': C}
json.dump(out, open(os.path.join(os.path.dirname(__file__), '..', 'contracts', 'contracts.json'), 'w'), indent=1, ensure_ascii=False)
print(len(C))
