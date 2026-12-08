# monday.com

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. The query below is a lead.

## At a glance

- **Family:** 7, planning and tracking work (trackers), and close to the bare skeleton.
- **Memory for:** boards, which are tables of items with typed, coloured columns that each team defines.
- **Engine:** none on the content. Recipes of the form "when this changes, do that".
- **Speak to it:** a GraphQL interface.
- **Unlike its family:** sold to every department, on colour and ease. Its default status column has three values: working on it, done, and stuck.

## Made because

Founded in Tel Aviv in 2012. It took the spreadsheet tracker that every team already kept and gave its columns types: a person, a date, a status. Anyone could build a board in minutes.

## What it holds

- **Board > groups > items > subitems.**
- **Columns:** status, people, date, timeline, numbers, formula, files, a link to items on another board, and a "mirror" that shows a column from the linked board.
- **Updates:** a conversation attached to each item.
- **Activity log:** who changed which cell, when.
- **Automations, forms and dashboards.**

**Ask the tool what it holds:** for a board, its columns with their ids and types. Meaning is entirely local.

## The six things

Who and when for each change, through the log. Everything else depends on which columns the team made.

## Exits

"Stuck" is a named state for a standing mismatch, present on every new board. Nothing says what happens to a stuck item.

## Speak to it

`https://api.monday.com/v2`, with a query such as `{ boards(ids: <id>) { columns { id title type } items_page(limit: 100) { items { id name column_values { id text } } } } }`.

## Hollow use

Items red and stuck for months. A board per person, each a private list in a shared tool.

## Without it

All of it.

## Probes

None. Not exercised here.
