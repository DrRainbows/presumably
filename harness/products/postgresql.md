# PostgreSQL

Open source.

## Status

Recalled on 2026-11-26; known well. Its command line is not installed on this machine. One fact was seen here: the compose file of this project's modelling lab starts a `postgres:15` container as the store behind the modelling server. That container was not running and was not queried.

## At a glance

- **Family:** 18, integration and data (data platforms).
- **Memory for:** tables, for any application.
- **Engine:** a relational database that can be extended with new types, indexes and whole capabilities: maps, time series, search by similarity.
- **Speak to it:** SQL, and the `psql` command line.
- **Unlike its family:** no company owns it. It grew from a university project of 1986 and is kept by a community. That is why every cloud offers it, why many products are built on it, and why it has not been pulled out from under its users.

## Speak to it

In `psql`:

- `\l` lists databases, `\dn` schemas, `\dt` tables, `\d <table>` one table's columns and constraints, `\du` roles.
- The schema `information_schema` and the catalogue `pg_catalog` hold the same as tables.
- `pg_stat_activity` shows who is connected and what is running.

Things an agent gets wrong:

- **`EXPLAIN ANALYZE` runs the statement.** On a statement that changes data, it changes data. Plain `EXPLAIN` does not.
- **Reading a product's tables directly,** as with any database: the meaning and the permissions live in the application above.

## The six things

It can restrict which rows a role may see, by a rule on the table itself.

## Same thing elsewhere

[pgvector](pgvector.md) adds search by similarity to it.

## Probes

None. Not installed here.
