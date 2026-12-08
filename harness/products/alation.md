# Alation

## Status

Recalled on 2026-11-26; known thinly. Not checked against the product.

## At a glance

- **Family:** 18, integration and data (catalogs and access rules for data).
- **Memory for:** a catalogue of a company's tables, columns and reports, with descriptions and a mark of trust on each.
- **Engine:** it reads the logs of queries to learn which tables people really use, how they join them, and who knows each one.
- **Unlike its family:** it fills itself from behaviour, where others wait for people to write. A table can be flagged endorsed, warned against or deprecated, and the flag shows up wherever someone is about to query it.

## Patterns frozen in

F7 (know who knows): the heaviest user of a table is found from the logs.

## Probes

None. It is a hosted service.
