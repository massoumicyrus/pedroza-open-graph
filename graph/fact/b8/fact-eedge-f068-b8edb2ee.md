# traversal_degree_1_count

`fact:EEDGE-F068` · type `fact` · [JSON](fact-eedge-f068-b8edb2ee.json)

## Record

- **id**: fact:EEDGE-F068
- **type**: fact
- **name**: traversal_degree_1_count
- **text**: 14617 objects carry degree=1 in graph/objects.jsonl (one degree from person:alfredo-pedroza); undirected BFS over graph/edges.jsonl from the central object reaches 10883 — the difference is preserved: the build's degree field was assigned from a richer link set than edges.jsonl alone
- **quote**: 14617 objects carry degree=1 in graph/objects.jsonl (one degree from person:alfredo-pedroza); undirected BFS over graph/edges.jsonl from the central object reaches 10883 — the difference is preserved: the build's degree field was assigned from a richer link set than edges.jsonl alone
- **src**: graph/objects.jsonl; graph/edges.jsonl; graph/stats.json | stats.json objects_by_degree; BFS cross-check this lane
- **evidence_status**: SOURCED (corpus counts)
- **observed_at**: 
- **predicate**: traversal_degree_1_count
- **provenance**: 

```json
[
 {
  "locator": "facts.jsonl:2192",
  "source_id": "document:napa-working-graph:2026-11-18:bf4d4b449b7a2f09",
  "source_sha256": "62a33402fec112c03f67ee1f371b280b7a8ffd9912bd9218517bd2229be00ce0"
 }
]
```

- **subject**: graph:pedroza
- **visibility**: public

- **value**: 

```json
{
 "date": "",
 "grade": "SOURCED (corpus counts)",
 "id": "EEDGE-F068",
 "object": "14617 objects carry degree=1 in graph/objects.jsonl (one degree from person:alfredo-pedroza); undirected BFS over graph/edges.jsonl from the central object reaches 10883 — the difference is preserved: the build's degree field was assigned from a richer link set than edges.jsonl alone",
 "predicate": "traversal_degree_1_count",
 "source": "graph/objects.jsonl; graph/edges.jsonl; graph/stats.json | stats.json objects_by_degree; BFS cross-check this lane",
 "subject": "graph:pedroza"
}
```


## Links out (this → other)

**about** (1)

- [Pedroza machine graph v1](../../graph/graph-pedroza-deb5c06f.md) `graph:pedroza`

