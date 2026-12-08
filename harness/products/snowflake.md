# Snowflake

## Status

Recalled on 2026-11-26; known in outline. Not checked against an account. Every statement below is a lead.

## At a glance

- **Family:** 18, integration and data (data platforms).
- **Memory for:** a company's data gathered for analysis: tables copied from its other systems, and tables derived from those.
- **Engine:** a SQL engine in the cloud. Storage is kept apart from computing, and computing is done by "warehouses" that start when a query arrives and stop when idle, billed by the second.
- **Speak to it:** SQL, through a web page, a command line, drivers and a REST interface.
- **Unlike its family:** it made the warehouse a service with nothing to tune. It can share a live table with another company without making a copy.

## What it holds

- **Databases, schemas, tables and views.**
- **Past states.** A table can be queried as it was at an earlier time, for a period the customer sets, and a dropped table can be brought back within it.
- **Roles and grants,** with rules that mask a column or hide rows by who is asking.
- **A record of use:** every query, who ran it, what it read and what it cost.

**Ask the tool what it holds:** the views under `INFORMATION_SCHEMA` in each database, and under `SNOWFLAKE.ACCOUNT_USAGE` for history.

## Speak to it

- `SHOW TABLES IN SCHEMA <db>.<schema>;` and `DESCRIBE TABLE <name>;`
- `SELECT ... FROM <table> AT (TIMESTAMP => '<time>'::timestamp_tz);` reads a past state.

Things an agent gets wrong:

- **Cost.** A query on a large warehouse starts it, and it bills until it stops.
- **Names.** A name written without quotation marks is stored in capitals.
- **Freshness of the usage views.** They run hours behind.
- **Safety.** In 2024 the data of many of its customers was taken with stolen passwords from accounts that had no second factor. A copy of everything in one place is as safe as its weakest login.

## The six things

Everything in it is a copy or a derivation. Who loaded a row is the loader's account. When it was loaded is kept if the loader writes it.

## Patterns frozen in

G5 (nothing erased), for a set period. G8 (point, do not copy), in the sharing.

## Probes

None. It is a hosted service.
