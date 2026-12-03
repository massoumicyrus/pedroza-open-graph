# HALL Wines and its owners

`article:hall-wines-ownership` · type `article` · [JSON](article-hall-wines-ownership-12aaabb7.json)

## Record

- **id**: article:hall-wines-ownership
- **type**: article
- **name**: HALL Wines and its owners
- **title**: HALL Wines and its owners
- **body**: 

```
[Main Street in St. Helena, Napa County](https://commons.wikimedia.org/wiki/File:USA-St._Helena-1212-1214-1218_Main_Street.jpg), Eugene Zelenko ([CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)).

HALL Wines identifies Craig and Kathryn Hall as its owners. The company identifies its legal operator as Hall Wines, LLC, doing business as HALL Wines.

Mike Reynolds is listed as President. The company says he was promoted to that role in 2006.
```

- **created_at**: 2026-11-15T00:45:35.747Z
- **fact_ids**: 

```json
[
 "fact:82a4ab559bc90922",
 "fact:75c90fe5738f2dce",
 "fact:e5f9526ed40fa599"
]
```

- **hero**: https://upload.wikimedia.org/wikipedia/commons/8/88/USA-St._Helena-1212-1214-1218_Main_Street.jpg
- **provenance**: 

```json
[
 {
  "source_id": "fact:82a4ab559bc90922"
 },
 {
  "source_id": "fact:75c90fe5738f2dce"
 },
 {
  "source_id": "fact:e5f9526ed40fa599"
 }
]
```

- **relations**: 

```json
[
 {
  "evidence": "fact:hall-wines:ownership:official",
  "relation": "about",
  "to": "company-hall-wines"
 }
]
```

- **sources**: 

```json
[
 {
  "id": "hall-ownership",
  "publisher": "HALL Wines",
  "quote": "HALL is owned by vintners Craig and Kathryn Hall.",
  "source_type": "website",
  "title": "HALL Wines ownership",
  "url": "https://hallwines.com/pages/hall-wines-palm-springs-visit-faq"
 },
 {
  "id": "hall-team",
  "publisher": "HALL Wines",
  "quote": "Mike was the founding winemaker at HALL and was promoted to President in 2006.",
  "source_type": "website",
  "title": "HALL Wines team",
  "url": "https://hallwines.com/pages/our-hall-team"
 },
 {
  "id": "hall-legal",
  "publisher": "HALL Wines",
  "quote": "Hall Wines, LLC, dba HALL Wines",
  "source_type": "website",
  "title": "HALL Wines legal operator",
  "url": "https://hallwines.com/pages/hall-wines-terms-of-service"
 }
]
```

- **visibility**: public
- **widgets**: 

```json
[
 {
  "query": {
   "graph": "pedroza",
   "kind": "person",
   "related": {
    "predicate": "owns",
    "to": "company-hall-wines"
   }
  },
  "title": "Owners",
  "type": "graph_query"
 },
 {
  "id": "hall-ownership",
  "type": "source"
 },
 {
  "id": "hall-team",
  "type": "source"
 },
 {
  "id": "hall-legal",
  "type": "source"
 }
]
```


## Links out (this → other)

**about** (1)

- [Hall Wines](../business/company-hall-wines-9271577d.md) `company-hall-wines`

**sourced_from** (3)

- [HALL Wines legal identity](../fact/b3/fact-75c90fe5738f2dce-b3837937.md) `fact:75c90fe5738f2dce`
- [HALL Wines ownership](../fact/8d/fact-82a4ab559bc90922-8da7ca5c.md) `fact:82a4ab559bc90922`
- [Mike Reynolds is listed as HALL president](../fact/84/fact-e5f9526ed40fa599-848cbe37.md) `fact:e5f9526ed40fa599`


## Links in (other → this)

**about** (1)

- [Complete Pedroza graph and site reconciliation](../document/ca/document-pedroza-reconciliation-2026-11-15-cadfc4c1.md) `document:pedroza-reconciliation-2026-11-15`


## Edit history

- 2026-11-15T00:45:51.285Z edit: Use the existing source widget ID convention and primary-source citations.
- 2026-11-16T06:20:45.178Z edit: Reference the already established canonical fact IDs in the article.
- 2026-11-18T08:08:07.612Z edit: Add a licensed cover photograph and its attribution to the published article.
