# MySQL

Open source. Owned by Oracle since 2010.

## Status

Recalled on 2026-11-26; known in outline. Not checked against a server.

## At a glance

- **Family:** 18, integration and data (data platforms).
- **Memory for:** the tables behind a large share of websites and web applications.
- **Speak to it:** SQL. `SHOW TABLES;` and `DESCRIBE <table>;` say what is there.
- **Unlike its family:** the database of the early web. When Oracle came to own it, its original author started a fork, MariaDB, which many systems now use in its place. Ask which of the two is installed. [ERPNext](erpnext.md) runs on the fork.

## Things an agent gets wrong

- **The character set named `utf8`** holds only part of Unicode. The full one is `utf8mb4`.
- **Older configurations** cut off or alter a value that does not fit, without an error.

## Probes

None. Not installed here.
