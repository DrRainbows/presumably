# Airtable

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every address below is a lead.

## At a glance

- **Family:** 7, planning and tracking work (trackers), and the bare skeleton with a real database under it.
- **Memory for:** bases of linked tables that a team designs itself, each record with typed fields, comments and a history.
- **Engine:** look-ups and roll-ups across linked tables; rules that act on changes; since 2025, software agents that fill fields record by record.
- **Speak to it:** a REST interface for records, and a second one that returns a base's schema.
- **Unlike its family:** it looks like a spreadsheet and is a relational database. It is the database of teams that have no database staff: content calendars, product roadmaps, inventories, research notes.

## Made because

Founded in San Francisco in 2012 on the view that most business software is a database with a form on top, and that people who can use a spreadsheet could build their own if tables could link to each other.

## What it holds

- **Base > tables > records.**
- **Fields:** text, number, single and multiple choice, a link to records in another table, look-up, roll-up, formula, attachment, person, created and modified time and person, an automatic number.
- **Views:** grid, board, calendar, timeline, form.
- **Interfaces:** screens laid over a base for particular roles.
- **Record history and comments.**
- **Synchronized tables,** shared from one base into another.

**Ask the tool what it holds:** `GET https://api.airtable.com/v0/meta/bases/<base>/tables` returns every table and field with its type.

## The six things

Created and modified, by whom, are available as fields and in each record's history. Everything else is whatever the team modelled. Check which fields are filled by an agent.

## Speak to it

`GET https://api.airtable.com/v0/<base>/<table>?filterByFormula=<formula>&pageSize=100`, with a bearer token. Results continue with an `offset`. Record, field and table ids begin `rec`, `fld` and `tbl`.

## Hollow use

A base its builder alone understands. Linked tables that were linked once and filled in by hand since.

## Without it

All of it.

## Probes

None. Not exercised here.
