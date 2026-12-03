#!/usr/bin/env python3
"""Write graph/ : the whole public graph as folders of files, one object per file,
each object both as Markdown (for people) and JSON (for programs), linked to its
neighbours. Input: data/ (written by tools/export.py). Run after export.py.

Layout rules (also written into graph/README.md):
  graph/<type>/<name>.md|.json          types with <= 1000 objects
  graph/<type>/<xx>/<name>.md|.json     types with  > 1000 objects; xx = first 2 hex of sha256(id)
  <name> = slug(id)[:60] + '-' + first 8 hex of sha256(id)
  graph/_lookup/<xx>.json               {id: path} for every id whose sha256 starts with xx
  graph/_sheets/<name>.md|.json          source_observation + source_value rows, grouped by the
                                         spreadsheet tab they were read from
  graph/_files/<sha8>.<ext>              documents embedded in source_content objects, decoded
"""
import json, os, glob, hashlib, re, base64, shutil, collections

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
DATA, OUT = os.path.join(ROOT, 'data'), os.path.join(ROOT, 'graph')
REPO = 'massoumicyrus/pedroza-open-graph'
RAW = 'https://raw.githubusercontent.com/%s/main/' % REPO
CAP = 200          # neighbours listed per relation per direction in one object file
SHARD_OVER = 1000
SHEET_TYPES = {'source_observation', 'source_value'}
EXT = {'application/pdf': 'pdf', 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet': 'xlsx',
       'text/html': 'html', 'text/plain': 'txt', 'application/json': 'json', 'image/png': 'png', 'image/jpeg': 'jpg',
       'application/msword': 'doc', 'text/csv': 'csv'}

sha = lambda s: hashlib.sha256(s.encode()).hexdigest()
def slug(s, n=60):
    s = re.sub(r'[^A-Za-z0-9]+', '-', s).strip('-').lower()
    return (s[:n].strip('-') or 'x')
def tslug(t): return re.sub(r'[^a-z0-9]+', '_', (t or 'untyped').lower()).strip('_') or 'untyped'

print('loading')
objs = {}
for f in sorted(glob.glob(os.path.join(DATA, 'objects', '*.jsonl'))):
    for l in open(f): o = json.loads(l); objs[o['id']] = o
edges = [json.loads(l) for f in sorted(glob.glob(os.path.join(DATA, 'edges*.jsonl'))) for l in open(f)]
aliases = [json.loads(l) for l in open(os.path.join(DATA, 'aliases.jsonl'))]
contract = json.load(open(os.path.join(DATA, 'contract.json')))

if os.path.exists(OUT): shutil.rmtree(OUT)
by_type = collections.defaultdict(list)
for i, o in objs.items(): by_type[o.get('type') or 'untyped'].append(i)

# ---- paths
path = {}       # id -> path (without extension) relative to repo root, or sheet path + '#row-N'
for t, ids in by_type.items():
    if t in SHEET_TYPES: continue
    for i in ids:
        h = sha(i)
        base = 'graph/%s/' % tslug(t) + (h[:2] + '/' if sum(len(by_type[x]) for x in by_type if tslug(x) == tslug(t)) > SHARD_OVER else '')
        path[i] = base + slug(i) + '-' + h[:8]

sheets = collections.defaultdict(list)   # source_id -> [observation]
for i in by_type.get('source_observation', []):
    o = objs[i]; sheets[o.get('source_id') or ((o.get('provenance') or [{}])[0].get('source_id')) or 'unknown'].append(o)
sheet_path = {s: 'graph/_sheets/' + slug(s) + '-' + sha(s)[:8] for s in sheets}
value_home = {}
for s, rows in sheets.items():
    for o in rows:
        path[o['id']] = sheet_path[s] + '#row-%s' % (o.get('row') or o['id'])
        v = o.get('value_ref')
        if v and v not in value_home: value_home[v] = path[o['id']]
orphan_values = [i for i in by_type.get('source_value', []) if i not in value_home]
for i in by_type.get('source_value', []):
    path[i] = value_home.get(i) or 'graph/_sheets/_unattached-values#' + i

def name(i):
    o = objs.get(i) or {}
    return str(o.get('name') or o.get('title') or i).replace('\n', ' ')[:160]

def compact(v):
    if isinstance(v, dict): return {k: compact(x) for k, x in v.items() if x not in (None, '', [], {})}
    if isinstance(v, list): return [compact(x) for x in v]
    return v

def rel(frm, to):
    """relative link from file frm (no ext) to target (no ext, maybe #anchor), as .md"""
    tp, _, anc = to.partition('#')
    r = os.path.relpath(tp + '.md', os.path.dirname(frm))
    return r + ('#' + anc if anc else '')

# ---- adjacency
out_e = collections.defaultdict(lambda: collections.defaultdict(list))
in_e = collections.defaultdict(lambda: collections.defaultdict(list))
for e in edges:
    out_e[e['from']][e['relation']].append(e)
    in_e[e['to']][e['relation']].append(e)
alias_of = collections.defaultdict(list)
for a in aliases: alias_of[a['canonical_id']].append(a['alias_id'])

def write(p, text):
    full = os.path.join(ROOT, p); os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, 'w') as fh: fh.write(text)

def neigh(i, table, other):
    res, md = {}, []
    for r in sorted(table.get(i, {})):
        es = table[i][r]
        res[r] = {'count': len(es), 'listed': min(len(es), CAP),
                  'items': [{'id': e[other], 'name': name(e[other]), 'path': path.get(e[other], '') + ('' if '#' in path.get(e[other], '#') else '.json'),
                             'edge_id': e.get('id'), 'evidence_status': e.get('evidence_status')} for e in es[:CAP]]}
    return res

def md_value(v):
    if isinstance(v, str):
        return v if '\n' not in v and len(v) < 300 else '\n\n```\n' + v + '\n```\n'
    if v is None or isinstance(v, (int, float, bool)): return '`%s`' % json.dumps(v)
    return '\n\n```json\n' + json.dumps(v, ensure_ascii=False, indent=1) + '\n```\n'

FIRST = ['id', 'type', 'name', 'title', 'text', 'quote', 'statement', 'src', 'evidence_status']
def render(i, p, record, extra_md=''):
    o = record
    outs, ins = neigh(i, out_e, 'to'), neigh(i, in_e, 'from')
    j = {'about_this_file': 'One object of the Pedroza / Napa public graph. "record" is the object exactly as '
                            'published. "out" and "in" are its relationships: out = this object -> other, in = other -> this. '
                            'Each relation lists at most %d neighbours; "count" is the true total (all are in data/edges*.jsonl). '
                            '"path" is the neighbour\'s file in this repository. Start of the graph: graph/README.md.' % CAP,
         'id': i, 'type': o.get('type'), 'name': name(i), 'md': p + '.md', 'json': p + '.json', 'url': RAW + p + '.json',
         'aliases': alias_of.get(i, []), 'record': o, 'out': outs, 'in': ins}
    write(p + '.json', json.dumps(j, ensure_ascii=False, indent=1) + '\n')
    L = ['# ' + name(i), '', '`%s` · type `%s` · [JSON](%s)' % (i, o.get('type'), os.path.basename(p) + '.json'), '']
    if alias_of.get(i): L += ['Also recorded under: ' + ', '.join('`%s`' % a for a in alias_of[i][:50]), '']
    L += ['## Record', '']
    keys = [k for k in FIRST if k in o] + sorted(k for k in o if k not in FIRST and k not in ('value',) )
    for k in keys:
        if k in ('history',): continue
        L.append('- **%s**: %s' % (k, md_value(o[k])))
    if extra_md: L += ['', extra_md]
    for title, table, other in (('Links out (this → other)', outs, 'to'), ('Links in (other → this)', ins, 'from')):
        if not table: continue
        L += ['', '## ' + title, '']
        for r, v in table.items():
            L.append('**%s** (%d%s)' % (r, v['count'], '' if v['count'] <= CAP else ', first %d listed' % CAP))
            L.append('')
            for it in v['items']:
                tgt = path.get(it['id'])
                L.append('- ' + ('[%s](%s)' % (it['name'].replace('[', '(').replace(']', ')'), rel(p, tgt)) if tgt else it['name']) + ' `%s`' % it['id'])
            L.append('')
    if o.get('history'):
        L += ['', '## Edit history', ''] + ['- %s %s: %s' % (h.get('at', ''), h.get('action', ''), h.get('reason', '')) for h in o['history']]
    write(p + '.md', '\n'.join(L) + '\n')

print('objects')
for t, ids in by_type.items():
    if t in SHEET_TYPES: continue
    for i in ids:
        o = objs[i]; extra = ''
        if t == 'source_content' and isinstance(o.get('value'), dict) and o['value'].get('data'):
            v = o['value']; ext = EXT.get(v.get('media_type'), 'bin')
            fp = 'graph/_files/%s.%s' % (sha(i)[:8], ext)
            raw = base64.b64decode(v['data']) if v.get('encoding') == 'base64' else v['data'].encode()
            full = os.path.join(ROOT, fp); os.makedirs(os.path.dirname(full), exist_ok=True); open(full, 'wb').write(raw)
            o = {**o, 'value': {k: x for k, x in v.items() if k != 'data'}, 'decoded_file': fp}
            extra = '**Document:** [%s](%s) (%s, %d bytes, decoded from this record\'s base64 `value.data`)' % (
                os.path.basename(fp), os.path.relpath(fp, os.path.dirname(path[i])), v.get('media_type'), len(raw))
        elif 'value' in o:
            extra = '- **value**: ' + md_value(o['value'])
        render(i, path[i], o, extra)

print('sheets')
for s, rows in sheets.items():
    p = sheet_path[s]; rows.sort(key=lambda o: (o.get('row') or 0, o['id']))
    src = objs.get(s)
    J = {'about_this_file': 'Rows read from one spreadsheet tab. Each row is a source_observation (where it was read) '
                            'joined to its source_value (the cell values). Row ids are the graph ids.',
         'source_id': s, 'source': src, 'rows': []}
    L = ['# Sheet rows: ' + (name(s) if s in objs else s), '', '`%s` · %d rows · [JSON](%s)' % (s, len(rows), os.path.basename(p) + '.json'), '']
    if s in path: L += ['Source object: [%s](%s)' % (name(s), rel(p, path[s])), '']
    for o in rows:
        v = objs.get(o.get('value_ref') or '', {}).get('value')
        c = compact({k: x for k, x in o.items() if k not in ('id', 'type', 'visibility', 'value_ref', 'row')})
        J['rows'].append({'row': o.get('row'), 'id': o['id'], 'value_ref': o.get('value_ref'), 'values': v, 'observation': c})
        if v is None: v = [o.get('title') or o.get('name') or ''] + ['%s: %s' % (k, x) for k, x in (c.get('fields') or {}).items()]
        cells = ' | '.join(str(c).replace('\n', ' ').replace('|', '/') for c in (v if isinstance(v, list) else [v]))
        L.append('<a id="row-%s"></a>**row %s** `%s`  ' % (o.get('row') or o['id'], o.get('row') or '', o['id']))
        L.append(cells[:4000]); L.append('')
    write(p + '.json', json.dumps(J, ensure_ascii=False, indent=1, default=str) + '\n')
    write(p + '.md', '\n'.join(L) + '\n')
if orphan_values:
    write('graph/_sheets/_unattached-values.json', json.dumps([objs[i] for i in orphan_values], ensure_ascii=False, indent=1))
    write('graph/_sheets/_unattached-values.md', '# Row values not referenced by any row\n\n' + '\n'.join(
        '<a id="%s"></a>`%s`: %s\n' % (i, i, json.dumps(objs[i].get('value'), ensure_ascii=False)[:4000]) for i in orphan_values))

print('lookup + indexes')
lk = collections.defaultdict(dict)
for i, p in path.items():
    lk[sha(i)[:2]][i] = p + ('' if '#' in p else '.json')
for a in aliases:
    if a['canonical_id'] in path: lk[sha(a['alias_id'])[:2]][a['alias_id']] = path[a['canonical_id']] + '.json'
for k, v in lk.items(): write('graph/_lookup/%s.json' % k, json.dumps(v, ensure_ascii=False, indent=0, sort_keys=True))

types_md = []
folders = collections.defaultdict(list)
for t in by_type: folders[tslug(t)].append(t)
for t in sorted(by_type, key=lambda t: (-len(by_type[t]), t)):
    if folders[tslug(t)][0] != t and t not in SHEET_TYPES:
        types_md.append('| `%s` | %s | [%s/](%s/README.md) |' % (t, format(len(by_type[t]), ','), tslug(t), tslug(t))); continue
    ids = sorted((i for tt in (folders[tslug(t)] if t not in SHEET_TYPES else [t]) for i in by_type[tt]), key=lambda i: name(i).lower())
    if t in SHEET_TYPES:
        types_md.append('| `%s` | %s | [_sheets/](_sheets/README.md) |' % (t, format(len(ids), ','))); continue
    d = 'graph/' + tslug(t)
    types_md.append('| `%s` | %s | [%s/](%s/README.md) |' % (t, format(len(ids), ','), tslug(t), tslug(t)))
    if len(ids) > SHARD_OVER:
        groups = collections.defaultdict(list)
        for i in ids: groups[sha(i)[:2]].append(i)
        for g, gi in groups.items():
            write('%s/%s/README.md' % (d, g), '# %s, group %s\n\n%d objects.\n\n' % (t, g, len(gi)) + '\n'.join(
                '- [%s](%s) `%s`' % (name(i).replace('[', '(').replace(']', ')'), os.path.basename(path[i]) + '.md', i) for i in gi) + '\n')
            write('%s/%s/index.json' % (d, g), json.dumps([{'id': i, 'name': name(i), 'path': path[i] + '.json'} for i in gi], ensure_ascii=False, indent=1))
        body = ('%d objects, too many for one page, so they are split into 256 groups by the first two hex characters '
                'of sha256(id). Find one object by name with `grep` in [index.json](index.json) or `data/index.tsv`.\n\n' % len(ids)
                + '\n'.join('- [group %s](%s/README.md) (%d)' % (g, g, len(groups[g])) for g in sorted(groups)))
    else:
        body = '%d objects.\n\n' % len(ids) + '\n'.join('- [%s](%s) `%s`' % (name(i).replace('[', '(').replace(']', ')'), os.path.basename(path[i]) + '.md', i) for i in ids)
    write(d + '/README.md', '# Type: %s\n\n' % t + body + '\n')
    write(d + '/index.json', json.dumps([{'id': i, 'name': name(i), 'path': path[i] + '.json'} for i in ids], ensure_ascii=False, indent=1))
write('graph/_sheets/README.md', '# Spreadsheet rows\n\nRows the graph read from spreadsheets (types `source_observation` and `source_value`), one file per sheet tab.\n\n' + '\n'.join(
    '- [%s](%s) (%d rows) `%s`' % ((name(s) if s in objs else s).replace('[', '('), os.path.basename(sheet_path[s]) + '.md', len(r), s) for s, r in sorted(sheets.items(), key=lambda kv: -len(kv[1]))) + '\n')

root = '''# graph/ — the graph as folders of files

Every public object of the Pedroza / Napa graph has two files here: `<name>.md` to read and `<name>.json`
for programs. Both list the object's relationships, and each relationship links to the other object's file,
so you can follow the graph by clicking. Data version: dataset `{ds}`, live revision `{rev}`.

## Find an object

- By type: the table below. Each type folder has a README listing every object in it.
- By name: search `data/index.tsv` (id, type, name), or use GitHub's file finder (press `t`) and type a word.
- By id (works for programs, no search needed):
  1. compute `sha256(id)` and take its first two hex characters `xx`;
  2. read `graph/_lookup/xx.json`; it maps every id (and every alias) starting with `xx` to its file.

## Use it as a web API

Every file is served at `{raw}<path>`, read-only, no key, with CORS. So for example:

```
GET {raw}graph/_lookup/<xx>.json          id -> path
GET {raw}<path>.json                       one object, its record and its relationships
GET {raw}graph/<type>/index.json           every object of one type (id, name, path)
```

In each object JSON: `record` is the object as published; `out` / `in` group its relationships by relation
name, each with `count` (true total) and up to {cap} listed neighbours (`id`, `name`, `path`). Complete
relationship lists are in `data/edges.part-*.jsonl`.

## Special folders

- `_sheets/` — spreadsheet rows the graph was built from, one page per sheet tab, row by row.
- `_files/` — original documents (PDF, XLSX) that the graph stores inside `source_content` objects, decoded.
- `_lookup/` — id → file maps, described above.

## Types

| Type | Objects | Folder |
|---|---:|---|
'''.format(ds=contract['dataset_revision'], rev=contract['live_revision'], raw=RAW, cap=CAP)
write('graph/README.md', root + '\n'.join(types_md) + '\n')
n = sum(len(fs) for _, _, fs in os.walk(OUT))
print('files', n)
