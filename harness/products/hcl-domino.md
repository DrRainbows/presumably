# HCL Domino

Better known as Lotus Notes. Owned by IBM from 1995 and by HCL since 2019.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 7, planning and tracking work (the skeleton sold bare), and 16, speech.
- **Memory for:** databases of documents, each document a loose set of fields, copied between servers and laptops and kept in step.
- **Engine:** replication, including while disconnected; signing and encryption down to a single field; agents that run on a schedule.
- **Speak to it:** in current versions, a REST interface per database. Its design and documents can also be exported as XML.
- **Unlike its family:** it did in 1989 what the collaboration, wiki and low-code products of thirty years later do, and thousands of organizations still run applications written in it in the 1990s. Its document carried, as built-in fields, most of what this project calls the six things.

## Made because

Three engineers who had used a university's shared notes system built a commercial one. Companies used it for mail and for an enormous number of small workflow applications: travel requests, engineering change notices, quality reports. Many quality systems certified in the 1990s were Notes databases.

## What it holds

- **A document** with whatever items it was given, and a `Form` item saying what kind of document it is.
- **Two ids:** a universal id, the same in every copy of the database, and a note id local to one copy.
- **Built into every document:** `$UpdatedBy`, the list of everyone who has edited it; `$Revisions`, the times of those edits; and on a reply, `$REF`, the id of the document it answers.
- **Readers and Authors fields:** names stored in the document itself that say who may read it and who may edit it.
- **Signatures** on a document or on one section of it.
- **Conflict documents:** when two copies were edited apart, the losing version is kept as a visible document and not discarded.
- **Views,** which are indexes over documents, and an access list per database.

## The six things

| Thing | In a Notes document |
|---|---|
| Kind | The `Form` item, by the builder's choice |
| Who, and with what authority | `$UpdatedBy`, and signatures on sections |
| When | `$Revisions` |
| Basis | not held |
| What it answers | `$REF` on a reply |
| Who may read | Readers fields, travelling with the document |

Five of six, as fields, in 1989.

## Exits

None built in. A replication conflict is kept as a record for a person to settle, which is a mismatch made visible and not resolved silently.

## Patterns frozen in

G14 (fix the envelope, leave the content), long before the name: a few system fields on every document, whatever its form.

## Hollow use

Little, in what survives: an application still running after thirty years is being used. The risk is that nobody alive knows its rules.

## Without it

All of it. What stays is the lesson: the applications outlived the product's fashion because they held a company's actual practice.

## Probes

None. Not installed here.
