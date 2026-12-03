#!/usr/bin/env python3
"""Rebuild the public Pedroza / Napa graph files in data/ from the build's store.

Run:  python3 tools/export.py [--raw .raw] [--out data]
Needs: the owner store key in ~/.misc-sheets-key ONLY to download the raw parts
       (step 1). Steps 2-4 run offline on the downloaded parts.

What it does, in order:
 1. Downloads state/graphs/pedroza/head.json, live.json and every partition the
    head names (index, edges, entry, text and object parts) into .raw/.
 2. Applies the same public-visibility rule the live site applies
    (src/article-graph.js `visible`):
      - an object is published only if it is not in live.deleted and its
        visibility is not "private";
      - an object carrying canonical_id is an alias: it is written to
        aliases.jsonl and its edges are moved onto the canonical object;
      - an edge is published only if both ends are published; duplicate
        (from, relation, to) triples are written once;
      - history[].previous (earlier full copies) is dropped, as the site does
        for public readers.
 3. Writes data/ (see README.md, section "Files").
 4. Writes MANIFEST.sha256 over every file in data/.
"""
import json, os, sys, gzip, hashlib, argparse, subprocess, collections, sqlite3

ap = argparse.ArgumentParser()
ap.add_argument('--raw', default=os.path.join(os.path.dirname(__file__), '..', '.raw'))
ap.add_argument('--out', default=os.path.join(os.path.dirname(__file__), '..', 'data'))
ap.add_argument('--skip-download', action='store_true')
ap.add_argument('--chunk-mb', type=int, default=45)
ap.add_argument('--sqlite', default=None, help='also write a SQLite file here')
a = ap.parse_args()
RAW, OUT = os.path.abspath(a.raw), os.path.abspath(a.out)
ORIGIN = 'https://miscsubjects.com'
ROOT = 'state/graphs/pedroza/'
os.makedirs(os.path.join(RAW, 'parts'), exist_ok=True)


def get(key, dest):
    k = open(os.path.expanduser('~/.misc-sheets-key')).read().strip()
    for t in range(5):
        r = subprocess.run(['curl', '-s', '-m', '600', '-H', 'x-sheets-key: ' + k, '-o', dest + '.tmp',
                            '-w', '%{http_code}', ORIGIN + '/api/r2/objects?key=' + ROOT + key],
                           capture_output=True, text=True)
        if r.stdout == '200':
            os.replace(dest + '.tmp', dest); return
    raise SystemExit('download failed: ' + key)


def part(pid):
    f = os.path.join(RAW, 'parts', pid + '.json')
    if not os.path.exists(f):
        if a.skip_download: raise SystemExit('missing part ' + pid)
        get('parts/' + pid + '.json', f)
    with open(f) as fh: return json.load(fh)


if not a.skip_download:
    get('head.json', os.path.join(RAW, 'head.json'))
    get('live.json', os.path.join(RAW, 'live.json'))
head = json.load(open(os.path.join(RAW, 'head.json')))
live = json.load(open(os.path.join(RAW, 'live.json')))
index, edgeman = part(head['index']), part(head['edges'])

# 1. entries: id -> {type, visibility, chunk}
entries = {}
for pid in index['entry_parts']:
    for r in part(pid)['entries']: entries[r['id']] = r
deleted = set(live.get('deleted', []))
lobj = live.get('objects', {})


def meta(i):
    return lobj.get(i) or entries.get(i)


def visible(i):
    if i in deleted: return False
    o = meta(i)
    return bool(o) and o.get('visibility') != 'private'


def canonical(i):
    seen = set()
    while lobj.get(i, {}).get('canonical_id'):
        if not visible(i): return i
        if i in seen: raise SystemExit('alias cycle at ' + i)
        seen.add(i); i = lobj[i]['canonical_id']
    return i


ids = set(entries) | set(lobj)
pub = sorted(i for i in ids if visible(i) and canonical(i) == i)
aliases = sorted(i for i in ids if visible(i) and canonical(i) != i)

# 2. load objects chunk by chunk
by_chunk = collections.defaultdict(list)
for i in pub:
    if i not in lobj: by_chunk[entries[i]['chunk']].append(i)
objs = {}
for ch, members in by_chunk.items():
    c = part(ch)['objects']
    for i in members: objs[i] = c[i]
for i in pub:
    if i in lobj: objs[i] = dict(lobj[i])
for i, o in objs.items():
    if o.get('type') == 'source_content' and o.get('content_partition'):
        o.update(part(o['content_partition'])['objects'][i])
        if i in lobj: o.update(lobj[i])  # live edits (corrections, redactions) win over the stored partition
    if 'history' in o:
        o['history'] = [{k: v for k, v in h.items() if k != 'previous'} for h in o['history']]

# 3. edges
edges = {}


def add(e):
    if not visible(e['from']) or not visible(e['to']): return
    f, t = canonical(e['from']), canonical(e['to'])
    if f == t or not visible(f) or not visible(t): return
    edges['|'.join((f, e['relation'], t))] = e if (f == e['from'] and t == e['to']) else {**e, 'from': f, 'to': t}


for pid in edgeman['edge_parts']:
    for e in part(pid)['edges']: add(e)
for e in live.get('edges', {}).values(): add(e)

# 4. write
if os.path.exists(OUT):
    for r, ds, fs in os.walk(OUT, topdown=False):
        for f in fs: os.remove(os.path.join(r, f))
        for d in ds: os.rmdir(os.path.join(r, d))
os.makedirs(os.path.join(OUT, 'objects'))
LIMIT = a.chunk_mb * 1024 * 1024


def slug(t):
    return ''.join(c if c.isalnum() else '_' for c in (t or 'untyped')).strip('_').lower() or 'untyped'


def write_rows(name, rows):
    """rows: iterable of dicts. Writes name.jsonl, or name.part-001.jsonl... when large."""
    files, n, buf, size = [], 0, [], 0
    def flush():
        nonlocal buf, size
        if not buf: return
        files.append(buf); buf, size = [], 0
    for r in rows:
        line = json.dumps(r, ensure_ascii=False, sort_keys=True, separators=(',', ':')) + '\n'
        if size + len(line.encode()) > LIMIT and buf: flush()
        buf.append(line); size += len(line.encode()); n += 1
    flush()
    names = []
    for k, lines in enumerate(files):
        fn = name + ('.jsonl' if len(files) == 1 else '.part-%03d.jsonl' % (k + 1))
        with open(os.path.join(OUT, fn), 'w') as fh: fh.writelines(lines)
        names.append(fn)
    return n, names


by_type = collections.defaultdict(list)
for i in pub: by_type[objs[i].get('type') or 'untyped'].append(i)
# types whose names differ only in punctuation (e.g. 'government body' / 'government_body') share one file
by_file = collections.defaultdict(list)
for t in by_type: by_file[slug(t)].append(t)
type_files = {}
for fslug, ts in sorted(by_file.items()):
    n, names = write_rows('objects/' + fslug, (objs[i] for i in sorted(i for t in ts for i in by_type[t])))
    for t in ts: type_files[t] = {'count': len(by_type[t]), 'files': names}
n_edges, edge_files = write_rows('edges', (edges[k] for k in sorted(edges)))
n_alias, alias_files = write_rows('aliases', ({'alias_id': i, 'canonical_id': canonical(i),
                                               'identity_evidence': lobj[i].get('identity_evidence')} for i in aliases))
# flat index: one line per object, tab-separated, for grep
with open(os.path.join(OUT, 'index.tsv'), 'w') as fh:
    fh.write('id\ttype\tname\n')
    for i in pub:
        o = objs[i]
        nm = str(o.get('name') or o.get('title') or '').replace('\t', ' ').replace('\n', ' ')[:300]
        fh.write('%s\t%s\t%s\n' % (i, o.get('type') or '', nm))
rel = collections.Counter(e['relation'] for e in edges.values())
contract = {
    'graph': 'pedroza', 'root': 'ENT-PERSON-PEDROZA',
    'dataset_revision': head['dataset'], 'live_revision': live.get('revision'), 'public_revision': live.get('public_revision'),
    'store_head_created_at': head.get('created_at'),
    'published': {'objects': len(pub), 'edges': n_edges, 'aliases': n_alias},
    'withheld_from_public': {'private_or_deleted_objects': len(ids) - len(pub) - len(aliases)},
    'types': {t: type_files[t] for t in sorted(type_files)},
    'relations': dict(sorted(rel.items())),
    'edge_files': edge_files, 'alias_files': alias_files,
    'store_counts_before_public_filter': head.get('counts'),
    'coverage': head.get('coverage'), 'verification': head.get('verification'),
}
json.dump(contract, open(os.path.join(OUT, 'contract.json'), 'w'), indent=1, ensure_ascii=False, sort_keys=True)

if a.sqlite:
    if os.path.exists(a.sqlite): os.remove(a.sqlite)
    db = sqlite3.connect(a.sqlite)
    db.executescript('''create table objects(id text primary key, type text, name text, json text);
      create table edges(id text, "from" text, relation text, "to" text, json text);
      create table aliases(alias_id text primary key, canonical_id text);''')
    db.executemany('insert into objects values(?,?,?,?)', ((i, objs[i].get('type'), objs[i].get('name') or objs[i].get('title'),
                    json.dumps(objs[i], ensure_ascii=False, sort_keys=True)) for i in pub))
    db.executemany('insert into edges values(?,?,?,?,?)', ((e.get('id'), e['from'], e['relation'], e['to'],
                    json.dumps(e, ensure_ascii=False, sort_keys=True)) for e in edges.values()))
    db.executemany('insert into aliases values(?,?)', ((i, canonical(i)) for i in aliases))
    db.executescript('create index e_from on edges("from"); create index e_to on edges("to"); create index o_type on objects(type);')
    db.commit(); db.close()

with open(os.path.join(OUT, '..', 'MANIFEST.sha256'), 'w') as fh:
    for r, ds, fs in sorted(os.walk(OUT)):
        for f in sorted(fs):
            p = os.path.join(r, f)
            fh.write('%s  %s\n' % (hashlib.sha256(open(p, 'rb').read()).hexdigest(), os.path.relpath(p, os.path.join(OUT, '..'))))
print(json.dumps(contract['published']), json.dumps(contract['withheld_from_public']))
