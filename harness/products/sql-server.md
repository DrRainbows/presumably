# SQL Server

From Microsoft.

## Status

Recalled on 2026-11-26; known in outline. Not checked against a system.

## At a glance

- **Family:** 18, integration and data (data platforms).
- **Memory for:** the tables behind most business software written for Windows, and many shop floor and quality systems.
- **Speak to it:** SQL in Microsoft's dialect.
- **Unlike its family:** it comes with a scheduler, a loading tool and a reporting tool, so small technology groups build whole systems on it alone.

## What it holds

A table can be declared "system-versioned". The database then keeps every earlier state of every row by itself, and `FOR SYSTEM_TIME AS OF <time>` reads the table as it was.

## Speak to it

The views `sys.tables`, `sys.columns` and those under `INFORMATION_SCHEMA` describe what is there.

## Patterns frozen in

G5 (nothing erased), as a setting on a table.

## Probes

None. Not installed here.
