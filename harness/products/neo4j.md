# Neo4j

## Status

Recalled on 2026-11-26; known in outline. Not checked against a server; it is not installed here. Every statement below is a lead.

## At a glance

- **Family:** 18, integration and data (graphs and ontology tools).
- **Memory for:** things and the relations between them, as nodes and directed links, each with a kind and with properties of its own.
- **Engine:** a database made for following links many steps deep, and a library of graph calculations.
- **Speak to it:** its query language, Cypher, in which a pattern is drawn in text. Its browser page is on port 7474 and its protocol on 7687.
- **Unlike its family:** the best known graph database, from Sweden in 2007. Its query language was the basis of the international standard for graph queries published in 2024.

## Speak to it

- `CALL db.labels()` and `CALL db.relationshipTypes()` list the kinds of node and link.
- `CALL db.schema.visualization()` shows how they connect.
- `MATCH (r:Requirement)-[:SATISFIED_BY]->(c:Component) RETURN r.id, c.name LIMIT 20` reads a pattern.

Things an agent gets wrong:

- **`MERGE`.** It creates what it does not find, so a slightly wrong pattern quietly adds duplicates.
- **Leaving out the kind or the direction** in a pattern, which makes the query scan everything.
- **`DETACH DELETE`.**

## The six things

A link can carry properties, so who made it, when, and on what basis can be stored on the link itself, if the designer chose to. Nothing is kept by default.

## Used for what it was not made for

It is the usual store when a company builds its own map of links between engineering records. Such a map is a copy, and has an age.

## Probes

None. Not installed here.
