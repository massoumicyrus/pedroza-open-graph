# Reconcile every actual production against276 canonical request scopes

`task:napa-countywide-production-crosswalk-20261116` · type `task` · [JSON](task-napa-countywide-production-crosswalk-20261116-02c5f494.json)

## Record

- **id**: task:napa-countywide-production-crosswalk-20261116
- **type**: task
- **title**: Reconcile every actual production against276 canonical request scopes
- **as_of**: 2026-11-21T02:26:05.927987+00:00
- **created_at**: 2026-11-16T11:50:14.864Z
- **delivery_status**: records_gap_open
- **fees_authorized_usd**: `0`
- **provenance**: 

```json
[
 {
  "basis": "Reconciled276 canonical request objects,145 prior inventory records,112 Dodd ledger scopes,18 exact portal submissions,tracked Recorder receipt and actual parcel replies",
  "observed_at": "2026-11-16T11:47:45.804336+00:00",
  "source_id": "task:napa-countywide-records-acquisition-2026-11-16"
 }
]
```

- **spec**: 

```
For each received batch, crosswalk every requested category,custodian,date range,system,attachment and metadata field to an exact produced file/hash/source. Preserve missing categories,withholding grounds,fees,extensions,review paths and duplicate-closure crosswalks. Acknowledgments,closures and generic links do not complete this task. Complete only when every material gap is resolved or explicitly documented with evidence.
```

- **state**: open
- **submissions_authorized**: `false`
- **visibility**: public

## Links out (this → other)

**part_of** (1)

- [Napa County historical decision inventory and adversarial records audit](task-napa-countywide-records-acquisition-2026-11-16-faee2f8f.md) `task:napa-countywide-records-acquisition-2026-11-16`

**related_to** (1)

- [Napa countywide records acquisition:48-category coverage matrix](../document/17/document-napa-countywide-coverage-matrix-20261116-17ad103b.md) `document:napa-countywide-coverage-matrix-20261116`


## Links in (other → this)

**related_to** (1)

- [Napa County historical decision inventory and adversarial records audit](task-napa-countywide-records-acquisition-2026-11-16-faee2f8f.md) `task:napa-countywide-records-acquisition-2026-11-16`


## Edit history

- 2026-11-16T11:50:24.114Z edit: Connect prepared coverage, tracker and gap evidence using existing canonical objects and relationship conventions
- 2026-11-21T02:28:45.578Z edit: Reconciled the filing register, cases and accessible records. Remaining scope and access gaps keep this task open.
