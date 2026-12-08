# dbt

"Data build tool". Open source at its core, with a hosted product.

## Status

Recalled on 2026-11-26; known well. Not checked against the product; it is not installed here. Every command below is a lead.

## At a glance

- **Family:** 18, integration and data (moving and shaping data).
- **Memory for:** how every table in a warehouse is derived from others: each table as one query in one file, under version control, with tests and descriptions beside it.
- **Engine:** it works out the order from the references between queries, runs them in the warehouse, and runs the tests.
- **Speak to it:** its command line. It also writes its whole state to files that programs can read.
- **Unlike its family:** it brought the habits of software development to analysts in 2016: files, review, tests and automated checks. It moves no data. Everything happens inside the warehouse.

## What it holds

- **Models:** each a `SELECT` statement. A model refers to another by `ref('name')`, and those references are the graph.
- **Sources:** the raw tables it starts from, each with a limit on how old its data may be.
- **Tests:** that a column is unique, is never empty, takes only listed values, or matches another table.
- **Descriptions** of tables and columns, and **exposures**: the dashboards and applications that depend on a model.

**Ask the tool what it holds:** after any run, `target/manifest.json` holds the whole graph and `target/run_results.json` the result of each step.

## Speak to it

- `dbt ls` lists everything in the project.
- `dbt source freshness` reports whether each source is older than its limit.
- `dbt run`, `dbt test` and `dbt build` change the warehouse. Ask first.

## The six things

Basis is its whole content: any figure can be traced back through the queries that made it. The freshness limit is a stored statement of how old is too old.

## Hollow use

Models with no tests. Tests that warn and never fail. Hundreds of models nobody queries.

## Patterns frozen in

G7 (computed, not stored), G4 (who said it, when, on what basis), D9 (let a machine make the check that recurs), C6 (which definition, which unit, as of when).

## Probes

None. Not installed here.
