# DuckDB

Open source.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product: neither its command line nor its Python library is installed here. Every statement below is a lead.

## At a glance

- **Family:** 18, integration and data (data platforms), and 17, personal.
- **Memory for:** tables in one file, or nothing at all: it can query data files where they lie.
- **Engine:** an analytical SQL engine that runs inside another program or as one small command, with no server.
- **Speak to it:** SQL.
- **Unlike its family:** from a Dutch research institute in 2019. It needs no installation to speak of and no account. It is the quickest way for a person or an assistant to ask questions of a pile of files.

## Speak to it

- `SELECT * FROM 'data.csv' LIMIT 5;` reads a file directly. The same works for other common file formats.
- `DESCRIBE <table>;` lists the columns.
- `SUMMARIZE <table>;` gives for every column its type, least and greatest value, count of distinct values and share of empty ones. It is "ask the tool what it holds" as one statement.

## Without it

It shows how little of a data platform is needed for most questions: files, and an engine pointed at them.

## Patterns frozen in

G13 (an engine does not care what it is pointed at).

## Probes

None. Not installed here.
