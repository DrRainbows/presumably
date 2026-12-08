# PROV-O

The provenance ontology of the World Wide Web Consortium, a standard since 2013.

## Status

Checked in part on 2026-11-26: the page at `https://www.w3.org/ns/prov-o` was fetched and contains the relation names given below (seen here). The rest was recalled the same day and is known in outline.

## At a glance

- **Family:** 18, integration and data (ontologies).
- **Memory for:** a vocabulary for saying where a thing came from.
- **Unlike its family:** small, and made for exactly one question. It is the standard form of this theory's "who said it, when, on what basis".

## What it says

Three kinds of thing:

- **An entity:** a document, a dataset, a version of either.
- **An activity:** something that happened over a time, used some entities and produced others.
- **An agent:** a person, an organization or a program that bears responsibility.

And relations among them, among which: an entity `wasGeneratedBy` an activity, `wasDerivedFrom` another entity and `wasAttributedTo` an agent; an activity `used` an entity and `wasAssociatedWith` an agent; and one agent `actedOnBehalfOf` another (seen here: the second, third and last).

## With this theory

"Acted on behalf of" is the relation between an assistant and the person it works for. An assistant typed it; the person is the author. The vocabulary already has the words for that.

It has no kinds of statement: an ask, a promise and a report are all entities to it.

## Patterns frozen in

G4 (who said it, when, on what basis), F12 (a person is the author).

## Probes

```probes
curl -s -L https://www.w3.org/ns/prov-o => actedOnBehalfOf
```
