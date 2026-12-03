#!/usr/bin/env python3
"""Write the whole public graph as ONE self-explaining JSON file: .raw/pedroza-graph.json
(published gzipped as a release asset). Input: data/ (from tools/export.py).
Streams; never holds the graph in memory. Indented one space per level, so it reads top to bottom.
"""
import json, os, glob

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
DATA = os.path.join(ROOT, 'data')
OUT = os.path.join(ROOT, '.raw', 'pedroza-graph.json')
REPO = 'massoumicyrus/pedroza-open-graph'
c = json.load(open(os.path.join(DATA, 'contract.json')))
p = c['published']

head = {
 "READ_ME_FIRST": [
  "This one file is the complete public Pedroza / Napa graph.",
  "It maps the official decisions of Alfredo Pedroza (Napa County Board of Supervisors) and the people, companies,",
  "campaign contributions, contracts, licenses, parcels, public-records requests and agency releases around them.",
  "",
  "The file has these top-level keys, in this order:",
  "  READ_ME_FIRST        this text",
  "  HOW_TO_QUERY         copy-paste commands",
  "  WHAT_THE_FIELDS_MEAN the fields you will see in objects and edges",
  "  WHAT_IT_DOES_NOT_CLAIM limits stated by the graph itself",
  "  VERSION              which revision of the graph this is",
  "  COUNTS               how many objects of each type and edges of each relation",
  "  objects              every public object, keyed by its id",
  "  edges                every public relationship: {from, relation, to}, with its source",
  "  aliases              other ids that name an object already in objects",
  "",
  "An object is a thing (a person, company, vote, contribution, document, request, fact).",
  "An edge says how two objects are related, e.g. {from: a donor, relation: contributed_to, to: a committee}.",
  "Every object and edge says where it came from (src, source_ids, provenance) and how well it is supported",
  "(evidence_status). Read those before relying on a record.",
  "",
  "Start with objects[\"ENT-PERSON-PEDROZA\"], then the edges whose from or to is that id.",
  "The same data, split into small linked files and a plain-language guide: https://github.com/%s" % REPO,
  "No account or key is needed for any of it."
 ],
 "HOW_TO_QUERY": {
  "note": "The file is large (about 1 GB). Tools that load it whole need a few GB of memory. For heavy querying use the SQLite file from the same release, or the per-type files in the repository.",
  "jq": [
   "jq '.objects[\"ENT-PERSON-PEDROZA\"]' pedroza-graph.json",
   "jq '.edges[] | select(.from==\"ENT-PERSON-PEDROZA\") | [.relation,.to]' pedroza-graph.json",
   "jq '[.objects[] | select(.type==\"hypothesis\") | {id, statement: .props.statement}]' pedroza-graph.json",
   "jq '.objects | to_entries[] | select((.value.name // \"\") | test(\"walt ranch\"; \"i\")) | .key' pedroza-graph.json"
  ],
  "python": [
   "import json",
   "g = json.load(open('pedroza-graph.json'))",
   "me = g['objects']['ENT-PERSON-PEDROZA']",
   "out = [e for e in g['edges'] if e['from'] == 'ENT-PERSON-PEDROZA']",
   "names = {i: o.get('name') for i, o in g['objects'].items()}",
   "for e in out: print(e['relation'], names.get(e['to']))"
  ],
  "duckdb": [
   "select o.key as id, o.value->>'type' as type from (select unnest(map_entries(objects)) as o from read_json('pedroza-graph.json', maximum_object_size=2000000000)) limit 10;"
  ],
  "sqlite": [
   "Download pedroza.sqlite.gz from https://github.com/%s/releases/latest, then gunzip it." % REPO,
   "sqlite3 pedroza.sqlite \"select relation, \\\"to\\\" from edges where \\\"from\\\"='ENT-PERSON-PEDROZA'\"",
   "Tables: objects(id, type, name, json), edges(id, from, relation, to, json), aliases(alias_id, canonical_id)."
  ]
 },
 "WHAT_THE_FIELDS_MEAN": {
  "id": "Permanent identifier. fact: ids are the first 16 hex of sha256(source URL + exact quote).",
  "type": "What kind of thing it is (person, decision, donor, fact, public_records_request, ...). Types are the labels the sources used; some overlap (organization, org, company, business) and are not merged.",
  "name / title": "Human label. Do not rely on it alone; open the record.",
  "text / props.statement / props.note": "The statement the object makes. Hypotheses and patterns keep theirs in props.statement / props.note.",
  "quote": "Exact words from the source.",
  "src / source_ids / provenance": "Where the record came from: URLs, source document ids and locators (row, page, file).",
  "evidence_status": "How it is supported. verified_primary_source = checked against the original public document; official_source_record / source_record / source_reported = copied as the source states it, not re-checked; owner_submitted = entered by the maintainer with an evidence link; historical_* = earlier working notes kept as context.",
  "visibility": "Always public in this file. Private objects are not included.",
  "history": "Edits: when, what, why, and the hash of the version before.",
  "value (source_content)": "A retained original document; value.data is base64, value.media_type says what it decodes to (usually PDF).",
  "edge": "{id, from, relation, to, evidence_status, provenance}. from and to are object ids, both present in objects."
 },
 "WHAT_IT_DOES_NOT_CLAIM": [
  "hypothesis objects are open questions, not findings. Each of three paths (airport lease, Vinedos financing, waste franchise) carries three alternative readings: conflict, disclosed-interest, ordinary-course. They are written as competing explanations; more than one can be partly true. The graph does not say which is true.",
  "pattern objects describe a measured arrangement in the records and state their own explanation and limits.",
  "Most objects are evidence plumbing, not real-world things: source_observation (a row or record read from a source), source_value (the cell values of a row) and fact (one sourced statement) make up about 86% of the objects.",
  "Historical source assertions are kept with their source; being here does not re-verify them.",
  "The graph lists what it cannot prove yet in COVERAGE_UNRESOLVED."
 ],
 "COVERAGE_UNRESOLVED": (c.get('coverage') or {}).get('unresolved', []),
 "VERSION": {"dataset_revision": c['dataset_revision'], "live_revision": c['live_revision'],
             "store_head_created_at": c['store_head_created_at'], "published": p,
             "withheld_private_or_deleted_objects": c['withheld_from_public']['private_or_deleted_objects']},
 "COUNTS": {"objects_by_type": {t: v['count'] for t, v in sorted(c['types'].items(), key=lambda kv: -kv[1]['count'])},
            "edges_by_relation": dict(sorted(c['relations'].items(), key=lambda kv: -kv[1]))},
}

def dump(v, lvl):
    s = json.dumps(v, ensure_ascii=False, indent=1, sort_keys=False)
    return s.replace('\n', '\n' + ' ' * lvl)

with open(OUT, 'w') as fh:
    fh.write('{\n')
    for k, v in head.items():
        fh.write(' %s: %s,\n' % (json.dumps(k), dump(v, 1)))
    fh.write(' "objects": {\n')
    first = True
    for f in sorted(glob.glob(os.path.join(DATA, 'objects', '*.jsonl'))):
        for l in open(f):
            o = json.loads(l)
            fh.write(('' if first else ',\n') + '  %s: %s' % (json.dumps(o['id'], ensure_ascii=False), dump(o, 2))); first = False
    fh.write('\n },\n "edges": [\n')
    first = True
    for f in sorted(glob.glob(os.path.join(DATA, 'edges*.jsonl'))):
        for l in open(f):
            fh.write(('' if first else ',\n') + '  ' + dump(json.loads(l), 2)); first = False
    fh.write('\n ],\n "aliases": [\n')
    first = True
    for l in open(os.path.join(DATA, 'aliases.jsonl')):
        fh.write(('' if first else ',\n') + '  ' + dump(json.loads(l), 2)); first = False
    fh.write('\n ]\n}\n')
print(OUT, os.path.getsize(OUT))
