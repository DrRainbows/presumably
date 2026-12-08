# Wikidata

Free, and edited by anyone, as its sister the encyclopedia is.

## Status

Checked in part on 2026-11-26: the public record of one item (Q42) was fetched. It carries a rank on every statement and, among more than a thousand values, one marked as an unknown value (seen here). The rest was recalled the same day and is known in outline.

## At a glance

- **Family:** 18, integration and data (ontologies), and 20, finding out.
- **Memory for:** statements about more than a hundred million things: people, places, works, species, companies, concepts.
- **Engine:** a public query service.
- **Speak to it:** `https://www.wikidata.org/wiki/Special:EntityData/<id>.json` returns one item (seen here). A query endpoint at `https://query.wikidata.org/sparql` answers the web's graph query language, with a time limit.
- **Unlike its family:** open to all, in the public domain, and the world's hub of identifiers: an item lists the same thing's number in thousands of other catalogues.

## What it holds

Each thing is an item with a number (Q42 is an author). Each property has a number too. A statement joins an item, a property and a value, and can carry:

- **Qualifiers:** when it held, or under what condition.
- **References:** where it was found.
- **A rank:** preferred, normal, or deprecated (seen here: the first two). A statement found to be wrong is kept and marked deprecated, with the reason.

A value can be an ordinary value, "unknown value" (there is one and nobody knows it), or "no value" (there is none) (seen here: the first two).

## With this theory

It is the envelope of a report, worked out in public at very large scale: the claim, when it held, on what basis, and its standing, with nothing erased and with "unknown" and "none" as answers.

## Things an agent gets wrong

- **Taking the first value.** Read the rank.
- **Sending many queries quickly,** or none that identify the client. Use a plain, general client name and no personal details.

## Patterns frozen in

G4 (who said it, when, on what basis), G5 (nothing erased), G9 (unknown is a value), G3 (a name that does not change).

## Probes

```probes
curl -s -A harness-check/1.0 https://www.wikidata.org/wiki/Special:EntityData/Q42.json => Douglas Adams
curl -s -A harness-check/1.0 https://www.wikidata.org/wiki/Special:EntityData/Q42.json => "rank"
```
