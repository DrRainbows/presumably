# Databricks

## Status

Recalled on 2026-11-26; known in outline. Not checked against an account.

## At a glance

- **Family:** 18, integration and data (data platforms).
- **Memory for:** a company's data as tables in open file formats in its own cloud storage, with the notebooks, jobs and learned models that work on them.
- **Engine:** a distributed engine for processing data, written by the company's founders at a university; SQL warehouses; and tools for training and serving models.
- **Speak to it:** SQL, notebooks in several languages, a command line and a REST interface.
- **Unlike its family:** the data stays in the customer's storage in a published format, and other engines can read it. It began with data science and added the warehouse; its main rival went the other way.

## What it holds

- **Tables** in a format that keeps a log of every change. `DESCRIBE HISTORY <table>` lists each change with who made it, when and by what operation, and an earlier version can be queried.
- **A catalogue** over everything, with grants, and a line of descent between tables that it records by itself as queries run.
- **Experiments and models:** each training run with its settings, its data and its results.

## The six things

The change log of a table is who and when for data. The automatic line of descent is basis for a derived table, kept without anyone having to write it down.

## Patterns frozen in

G4 (who said it, when, on what basis), G5 (nothing erased).

## Probes

None. It is a hosted service.
