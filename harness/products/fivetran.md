# Fivetran

It announced a merger with the maker of [dbt](dbt.md) in 2025; check how the two now stand.

## Status

Recalled on 2026-11-26; known thinly. Not checked against an account.

## At a glance

- **Family:** 18, integration and data (moving and shaping data).
- **Memory for:** connectors, each copying one source (a business application or a database) into a warehouse, with the state and schedule of each sync.
- **Engine:** it copies changes continuously and follows the source when its fields change.
- **Unlike its family:** it does the copying and nothing else, as a service that needs no code. The reshaping is left to be done inside the warehouse afterwards.

## Things an agent gets wrong

Its tables are copies with a delay. Each has a column saying when the row was last synced.

## Probes

None. It is a hosted service.
