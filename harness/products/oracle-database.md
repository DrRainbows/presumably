# Oracle Database

## Status

Recalled on 2026-11-26; known in outline. Not checked against a system.

## At a glance

- **Family:** 18, integration and data (data platforms).
- **Memory for:** the tables behind a large share of the world's business systems.
- **Engine:** a relational database with its own procedural language, in which much business logic has been written over forty years.
- **Speak to it:** SQL.
- **Unlike its family:** the first commercial SQL database, from 1979, and the default at large companies for decades. Many of the tools in other families keep their records in one.

## Speak to it

- The dictionary views `ALL_TABLES`, `ALL_TAB_COLUMNS` and `ALL_CONSTRAINTS` describe what is there.
- `SELECT ... FROM <table> AS OF TIMESTAMP <time>` reads a recent past state.

Things an agent gets wrong:

- **Reading a tool's database directly.** The tables of a product built on it are the vendor's private business. Their meaning is in the application, and a direct read skips the application's permissions.
- **Licensing.** Use is licensed by processor and by feature, and the vendor audits. Switching on a feature can create a debt.

## Probes

None. Not installed here.
