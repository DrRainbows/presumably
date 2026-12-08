# BigQuery

From Google.

## Status

Checked in part on 2026-11-26: the Google Cloud command line (version 565.0.0) is installed here and includes the BigQuery tool `bq` 2.1.31 (seen here). No query was run and no account was read. The rest was recalled the same day and is known in outline.

## At a glance

- **Family:** 18, integration and data (data platforms).
- **Memory for:** tables gathered for analysis, as in [Snowflake](snowflake.md).
- **Engine:** a SQL engine with no servers for the customer to see. A query is given as many machines as it needs for as long as it runs.
- **Speak to it:** SQL, through a web page, the `bq` command line and a REST interface.
- **Unlike its family:** by default it bills for the bytes a query reads, not for time.

## Speak to it

- `bq ls` and `bq show --schema <dataset>.<table>` describe what is there.
- `bq query --dry_run '<sql>'` says how many bytes the query would read and runs nothing. Use it before any query on an unknown table.
- The views under `INFORMATION_SCHEMA` list tables, columns and every job with who ran it and what it was billed.
- `... FOR SYSTEM_TIME AS OF <time>` reads a table as it was, up to a week back.

Things an agent gets wrong:

- **`SELECT *`.** It reads every column, and the bill follows the columns read.
- **`LIMIT`.** It shortens the answer and not the bill.

## Patterns frozen in

C9 (try it early where it is cheap), as the dry run: the tool will state the cost of an ask before it is made.

## Probes

```probes
gcloud --version => bq
```
