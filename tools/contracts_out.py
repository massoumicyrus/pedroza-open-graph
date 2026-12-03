#!/usr/bin/env python3
"""From contracts/contracts.json + contracts/results.json write CONTRACTS.md, contracts/sheet.html (paste into a Google Sheet)
and contracts/sheet.tsv. Run after tools/run_contracts.py."""
import json, os, html, shlex
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
D = os.path.join(ROOT, 'contracts')
spec = json.load(open(os.path.join(D, 'contracts.json')))
res = json.load(open(os.path.join(D, 'results.json')))
BLOB = 'https://github.com/massoumicyrus/pedroza-open-graph/blob/main/'
RAWU = 'https://raw.githubusercontent.com/massoumicyrus/pedroza-open-graph/main/'

def curl(s):
    parts = ['curl', '-sS', '-X', s['method']]
    for k, v in s['headers'].items():
        parts += ['-H', '%s: %s' % (k, v.replace('{{KEY}}', '$MISC_KEY'))]
    if s['body'] is not None: parts += ['--data-binary', json.dumps(s['body'], ensure_ascii=False)]
    parts.append(s['url'])
    out = []
    for p in parts:
        q = shlex.quote(p)
        out.append(q.replace("'\"'\"'", "'\\''") if '$MISC_KEY' not in p else '"' + p.replace('"', '\\"') + '"')
    return ' '.join(out)

def pretty(reply, ctype, limit):
    try: t = json.dumps(json.loads(reply), indent=1, ensure_ascii=False)
    except Exception: t = reply
    return t if len(t) <= limit else t[:limit] + '\n… (%d more characters; the full reply is in the file linked in this row)' % (len(t) - limit)

RULES = [
 'HOW THIS WORKS (read this first; no other context is needed)',
 'Every row below is one HTTP call to the Pedroza / Napa graph or to the articles on miscsubjects.com, ordered from least to most complex (LEVEL 1 to 6).',
 'Column A is the call, exactly as sent: method, url, headers, body. Column B is the reply it returned when it was run live (status, time, when, then the body).',
 'Anything that can send HTTP can make these calls: a browser address bar (GET rows), curl (column G), this sheet (menu Contracts > Run selected row), any programming language, any AI tool with web access.',
 'Levels 1-4 read. They need no account and no key. Level 1 reads files on GitHub and keeps working even if miscsubjects.com is down.',
 'Levels 5-6 write. They need the owner key in header x-terminal-key. In this sheet the key is written {{KEY}}; the sheet fills it in from Contracts > Set owner key (kept in your Google user settings, never in a cell). In curl it is $MISC_KEY.',
 'Changing anything that exists needs header if-match = the hash you got when you last read it. If someone changed it since, the reply is 412 with the current hash: read again, then resend. Nothing is ever overwritten blindly.',
 '{{row:N.path}} in a call means: take that value from the reply of call N (for example {{row:24.object.hash}} = the hash returned by call 24). The sheet fills these in when you run a row; curl shows the value used in the live run.',
 'Long lists come in pages. A reply with "next" gives the exact body for the next page; send it unchanged. next = null means you have everything.',
 'Status codes: 200 ok, 201 created, 401 key missing or wrong, 404 no such id, 409 already exists or the graph changed under a page cursor (start the list again), 412 stale hash, 429/503 busy (wait and retry).',
 'Every object says where it came from (src, source_ids, provenance) and how well it is supported (evidence_status). Read those before relying on a record.',
 'Full replies, the machine-readable list of calls and the runner: ' + BLOB + 'CONTRACTS.md',
]

LV = spec['levels']
rows, md = [], []
md += ['# Every REST contract, run live', '',
       'Each call to the Pedroza / Napa graph and to articles on miscsubjects.com: the exact request, and the reply it returned when it was run. '
       'Ordered from least to most complex. The same list as a Google Sheet that can run each row without code is described at the end.', '']
md += ['## How it works', ''] + ['- ' + r for r in RULES[1:-1]] + ['']
md += ['## Levels', '', '| Level | What | Calls |', '|---|---|---|']
for l, t in LV.items():
    ns = [c['n'] for c in spec['calls'] if str(c['level']) == str(l)]
    md.append('| %s | %s | %d–%d |' % (l, t, ns[0], ns[-1]))
md += ['', '## Summary of the live run', '', '| # | Level | Call | Method | Status | Time | As expected |', '|---|---|---|---|---|---|---|']
for c in spec['calls']:
    r = res[str(c['n'])]
    md.append('| [%d](#call-%d) | %s | %s | %s | %s | %.1f s | %s |' % (c['n'], c['n'], c['level'], c['title'], c['method'], r['status'], r['ms'] / 1000, 'yes' if r['ok'] else '**no**'))
md.append('')
cur = None
for c in spec['calls']:
    r = res[str(c['n'])]; s = r['sent']
    if c['level'] != cur:
        cur = c['level']; md += ['## Level %s' % cur, '', LV[str(cur)], '']
    contract = {'method': c['method'], 'url': c['url'], 'headers': c['headers'], 'body': c['body']}
    reply_file = 'contracts/replies/%02d.txt' % c['n']
    md += ['<a id="call-%d"></a>' % c['n'], '### %d. %s' % (c['n'], c['title']), '',
           '**Returns:** ' + c['returns'], '', '**Writes:** ' + c['writes'], '',
           '**Contract** (as written; `{{…}}` explained above):', '', '```json', json.dumps(contract, indent=1, ensure_ascii=False), '```', '',
           '**curl** (values as sent in the live run):', '', '```bash', curl(s), '```', '',
           '**Live reply:** HTTP %s, %d ms, %s bytes, %s, run %s. Expected %s: %s. [Full reply](%s)' % (r['status'], r['ms'], r['bytes'], r['content_type'] or 'no content type', r['at'], c['expect_status'], 'yes' if r['ok'] else 'NO', reply_file), '',
           '```', pretty(r['reply'], r['content_type'], 2500), '```', '']
    head = 'HTTP %s · %d ms · %s · %s bytes · expected %s: %s\nFull reply: %s%s\n\n' % (r['status'], r['ms'], r['at'], r['bytes'], c['expect_status'], 'yes' if r['ok'] else 'NO', RAWU, reply_file)
    rows.append([json.dumps(contract, indent=1, ensure_ascii=False), head + pretty(r['reply'], r['content_type'], 20000),
                 str(c['n']), 'LEVEL %s' % c['level'], c['title'], c['returns'], curl(s), c['writes']])
md += ['## Run it from a Google Sheet, no code', '',
       '1. Paste [contracts/sheet.html](contracts/sheet.html) (open it in a browser, select all, copy) into an empty Google Sheet, or import [contracts/sheet.tsv](contracts/sheet.tsv).',
       '2. Extensions > Apps Script: paste [contracts/sheet.gs](contracts/sheet.gs), save, reload the sheet. A **Contracts** menu appears.',
       '3. Select a row, Contracts > Run selected row: column B is replaced by the new reply. Writes (levels 5-6) need Contracts > Set owner key first.',
       '4. To make a new call, add a row: column A = {"method","url","headers","body"}, column C = a new number.', '',
       '## Run it again from a terminal', '', '```bash', 'python3 tools/run_contracts.py            # every call; reads the owner key from ~/.misc-sheets-key', 'python3 tools/run_contracts.py --only 1-20 # the no-key calls only', 'python3 tools/contracts_out.py            # rewrite this file and the sheet files', '```', '']
open(os.path.join(ROOT, 'CONTRACTS.md'), 'w').write('\n'.join(md))
HEAD = ['A · CONTRACT (method, url, headers, body)', 'B · LIVE REPLY', 'C · #', 'D · LEVEL', 'E · CALL', 'F · WHAT COMES BACK', 'G · CURL', 'H · WRITES']
allrows = [[r] + [''] * 7 for r in RULES] + [[''] * 8] + [HEAD] + rows
def td(v): return '<td>' + html.escape(v).replace('\n', '<br>') + '</td>'
open(os.path.join(D, 'sheet.html'), 'w').write('<meta charset="utf-8"><table>' + ''.join('<tr>' + ''.join(td(v) for v in r) + '</tr>' for r in allrows) + '</table>')
with open(os.path.join(D, 'sheet.tsv'), 'w') as f:
    for r in allrows: f.write('\t'.join('"' + v.replace('"', '""') + '"' if any(ch in v for ch in '\t\n"') else v for v in r) + '\n')
print(len(rows), 'rows; header at sheet row', len(RULES) + 2)
