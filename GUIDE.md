# Guide: what this is and how to use it

This guide is for people who aren't programmers. The [README](README.md) has the technical details.

## What this is

This is a record of the public business of Alfredo Pedroza, a member of the Napa County Board of Supervisors,
and of everything connected to it. It covers the votes he cast, the people and companies involved, the
campaign money given to his committees, the land, licenses and contracts, and the public-records requests
sent to government agencies along with what those agencies sent back.

It is not an article and it does not reach a verdict. It is the evidence, laid out so that anyone can check it
and draw their own conclusions.

## How it is built

Everything in it is either a **thing** or a **link between two things**.

- A **thing** (called an *object*) can be a person, a company, a board decision, a campaign contribution, a
  parcel of land, a document, a records request, or a single sourced statement (a *fact*).
- A **link** (called an *edge*) says how two things are related. For example: *Pedroza → voted_aye_on → a
  board decision*, *a donor → contributed_to → a campaign committee*, *a fact → about → a company*.

Every object and every link says **where it came from**: the web address, document, spreadsheet row or
agency release it was taken from. It also says **how well it is supported**:

| Label you will see | What it means |
|---|---|
| `verified_primary_source` | Checked against the original public document. |
| `official_source_record` | Copied from an official record (agenda, minutes, filing) as the record states it. |
| `source_record`, `source_reported` | Copied as the source states it. Not checked again. |
| `owner_submitted` | Entered by the person who maintains the graph, with a link to the evidence. |
| `historical_…` | Earlier working notes, kept for context. Treat them as leads, not facts. |

## What it contains (as of the version in the README)

- 227,538 objects and 495,692 links.
- Pedroza's record: about 2,900 recorded votes, plus motions he made or seconded, absences and recusals.
- 10,898 county matters (the countywide list of board decisions) and 555 decisions examined in detail.
- 1,823 people, about 1,900 companies, businesses and organizations, 209 donors, and 26 campaign committees.
- 161 parcels, 2,257 licenses and 43 contracts.
- 394 public-records requests and the agencies' replies, release notices and released documents.
- 54 original documents (53 PDFs and one spreadsheet) that you can open directly.

Most of the 227,538 objects are bookkeeping rather than real-world things. About 86% of them are rows read
from spreadsheets and agency systems (`source_observation`, `source_value`) or single sourced statements
(`fact`). They are kept so that every claim can be traced back to where it came from.

## What it can find

The graph exists to answer three questions:

1. Which scarce benefits did the county grant: permits, leases, franchises, contracts, approvals?
2. Who received them?
3. Did money move toward the people who made those decisions?

It can answer questions like these, from the records it holds:

- How did Pedroza vote on a given matter, and who moved and seconded it?
- Who contributed to his committees, how much and when, and did those contributors also have matters before
  the board?
- Who owns a company, which parcels does it hold, and which county decisions touched those parcels?
- What did each agency say in reply to each records request, and what is still outstanding?

It also writes down its own open questions. You'll find these in two kinds of object:

- **Hypotheses.** There are three lines of inquiry: the **airport lease** (the operator leases at Napa
  airport), the **Vinedos financing** (land next to Walt Ranch bought while Walt Ranch was before the
  board) and the **waste franchise** (the county's consent to a garbage-franchise sale). Each comes in three
  versions: *conflict*, *disclosed interest* and *ordinary course*. Each version states the strongest case
  for that reading, using the records. The graph does not choose between them, and more than one may be
  partly true.
- **Patterns.** These are arrangements measured in the records. One example is
  [14 contributions at exactly the $4,900 legal limit](graph/pattern/pattern-4900-limit-cluster-b434c3ca.md)
  that fall in two filing periods. Another is
  [9 entities that both gave money and had a role on the decision side](graph/pattern/pattern-donor-decision-collisions-17641f6c.md).
  Each pattern states its own innocent explanation where there is one. For the first, the $4,900 amount is
  set by county law.

The graph also lists **what it cannot prove yet**: records that were not released, original files it does
not have, and requests still pending. That list is in section 7 of the [README](README.md).

## What it does not do

- It does not accuse anyone. A link between a donor and a decision shows that both things are on the record.
  It does not show that one caused the other.
- It does not re-verify old claims. A statement taken from an old note or a news story stays labelled with
  that source.
- It leaves out anything the maintainer marked private, such as private contact details.

## How to use it

### If you just want to read

1. Open **[Alfredo Pedroza](graph/person/de/ent-person-pedroza-ded5664a.md)**. The page lists everything
   linked to him, grouped by type of link: his votes, his offices, the facts about him.
2. Click any name to go to that page. Every page works the same way: what the thing is, where it came from,
   and what it links to.
3. Other good places to start:
   - [the Walt Ranch appeal hearing, December 14, 2021](graph/decision/dec-2021-12-14-napa-21-1269-20117cc5.md)
   - [Friends of Alfredo Pedroza for Supervisor (campaign committee)](graph/committee/committee-1374964-8bb971be.md)
   - [one of the hypotheses: Vinedos financing, conflict reading](graph/hypothesis/hypothesis-vinedos-financing-conflict-2f3abca0.md)
   - [the list of every type of thing in the graph](graph/README.md)
4. To find something by name, press `t` on the GitHub page and type a word, such as `walt` or `airport`.
   You can also open [data/index.tsv](data/index.tsv) and search in your browser (Ctrl-F or Cmd-F).

### If you want to check a claim

Open the thing the claim is about and look at its **src**, **source_ids** or **provenance** lines. They give
the original document or web address, and often the page or row. Original documents held by the graph are in
[graph/_files/](graph/_files/), and each document's page links to its file. Then check the
**evidence_status** to see how strongly the record is supported.

### If you want everything at once

- Download everything as a zip:
  https://github.com/massoumicyrus/pedroza-open-graph/archive/refs/heads/main.zip
- Or get the single file `pedroza-graph.json.gz` from the
  [latest release](https://github.com/massoumicyrus/pedroza-open-graph/releases/latest). It is one file with
  everything in it, and it opens with its own instructions. It is large (about 850 MB once unzipped).
- The same release has `pedroza.sqlite.gz`, a database you can open with free tools such as
  [DB Browser for SQLite](https://sqlitebrowser.org).

### If you want to ask it questions over the web (no programming)

Every question the graph can answer is a web address or a short JSON message. [CONTRACTS.md](CONTRACTS.md)
lists 44 of them, from the simplest (open a file) to the most involved (change a record, publish an article).
Each one shows exactly what to send and the exact reply it gave when it was run. Calls 1–20 need no key: paste
the address into a browser, or copy the `curl` line into a terminal.

### If you use an AI assistant

Give it the address of this repository and ask your question. It can read the files directly. Ask it to
quote the record id and the source for every answer, so you can check what it tells you.

## Who can use it, and how it stays up

Anyone can use it. You don't need an account or a password. It is hosted on GitHub, so it does not depend on
any one website staying online. Every update is a new version, and old versions are kept. You can see when
each record changed and what it said before.
