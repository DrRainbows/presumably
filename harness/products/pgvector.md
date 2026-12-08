# pgvector

Open source. An extension to [PostgreSQL](postgresql.md).

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. The statement below is a lead.

## At a glance

- **Family:** 18, integration and data (stores for an assistant's memory and lookup).
- **Memory for:** fingerprints as a column in an ordinary table.
- **Speak to it:** SQL. A lead: `SELECT id FROM items ORDER BY embedding <=> '<fingerprint>' LIMIT 5;` returns the five nearest.
- **Unlike its family:** it is not a separate store. The fingerprints sit beside the rest of the record, in the same database, under the same transactions, joins and permissions. A rule that hides a row from a reader hides its fingerprint too.

## Without it

It answers the family's main hazard by not making the copy. Where the records already live in this database, nothing has to leave.

## Patterns frozen in

G8 (point, do not copy), A8 (a wall around what may be known) kept intact.

## Probes

None. Not installed here.
