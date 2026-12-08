# CodeQL

From GitHub, which bought its maker, Semmle, in 2019.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every command below is a lead.

## At a glance

- **Family:** 10, checking (static analysis).
- **Memory for:** a program turned into a database of facts about itself, queries that find a kind of flaw in any such database, and the alerts those queries raise.
- **Engine:** a query language over code. A query describes a flaw once (data from an untrusted source reaching a dangerous call with no check between) and finds every instance, in one code base or across thousands.
- **Speak to it:** the `codeql` command line, and for alerts, GitHub's interface.
- **Unlike its family:** when a new flaw is found anywhere, a query for it can be written and run over every repository at once. Free for open-source code; private code needs a paid licence.

## Made because

It began as research at Oxford on treating code as data that can be queried. The security use came from a simple need: after one vulnerability is found, find all its relatives. GitHub bought it to run on the code it hosts.

## What it holds

- **Database:** built from a code base, per language, usually by watching a build.
- **Queries and query packs:** the standard ones for each language, and anyone's own.
- **Results** in the SARIF format. A path result shows each step from source to sink.
- **On GitHub, alerts:** open; fixed (set automatically when a later analysis no longer finds it); or dismissed with a reason: false positive, won't fix, or used in tests.

## The six things

An alert's basis is the query and the path. Who dismissed it and why is kept.

## Speak to it

`codeql database create <folder> --language=<language> --source-root .` builds a database. `codeql database analyze <folder> <query pack> --format=sarif-latest --output=<file>` runs queries. Alerts on GitHub: `gh api repos/<owner>/<repo>/code-scanning/alerts`.

## Patterns frozen in

A11 (tell the others what broke), made executable: a lesson from one failure becomes a query everyone can run.

## Hollow use

Alerts dismissed as "used in tests" for code that ships; analysis switched on and its alerts never opened.

## Without it

Alerts fit a plain record. The query engine is computation.

## Probes

None. Not installed here.
