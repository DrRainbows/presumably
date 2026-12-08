# Quickbase

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. The query form below is a lead.

## At a glance

- **Family:** 7, planning and tracking work (the skeleton sold bare).
- **Memory for:** applications made of related tables, forms, reports and roles, built by operations staff.
- **Engine:** formula and summary fields; rules and integrations.
- **Speak to it:** a REST interface that refers to fields by number.
- **Unlike its family:** one of the first online databases for non-programmers, from 1999. Every table comes with five built-in fields: a record id, the date created, the date modified, the record owner, and who last modified it.

## Made because

An accounting software company built it for its own customers and spun it out in 2016. Construction firms, manufacturers and installers use it to track jobs, subcontractors and equipment, in applications their own people build.

## What it holds

Applications, tables, fields, relationships, reports, roles with rules down to the record and the field, and a history of changes.

**Ask the tool what it holds:** `GET https://api.quickbase.com/v1/tables?appId=<id>` and `GET /v1/fields?tableId=<id>`.

## The six things

The five built-in fields are the skeleton, given to every table without asking.

## Speak to it

`POST https://api.quickbase.com/v1/records/query` with a body such as `{"from": "<table id>", "select": [3, 6, 7], "where": "{6.EX.'Open'}"}`. The numbers are field ids, and the condition is in its own notation: field, operator, value.

## Probes

None. Not exercised here.
