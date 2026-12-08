# Notion

Its assistant, Notion AI, is described here too.

## Status

Recalled on 2026-11-26; known in outline. Not checked against a workspace. A connection to a Notion account exists in this session and was deliberately not used. Every address below is a lead, and the interface changed shape in 2025.

## At a glance

- **Family:** 16, speech (wikis and shared notes). Equally a tracker (family 7) and a personal notebook (family 17).
- **Memory for:** pages made of blocks, and databases whose rows are pages with typed properties.
- **Engine:** none on the content, beyond formulas and roll-ups in databases. Its assistant answers from the workspace and from connected tools, fills in properties from a page's text, records and summarizes meetings, and can carry out multi-step work.
- **Speak to it:** a REST interface. A connection sees only the pages a person has shared with it.
- **Unlike its family:** document and database are one thing. A row in a table opens into a full page. Small companies run their wiki, their tasks and their notes in it, in place of three tools.

## Made because

Founded in San Francisco in 2013 and rebuilt nearly from nothing a few years later. The idea was a set of building blocks from which anyone could assemble the tool they needed, without code. It spread through start-ups and students, one person or team at a time.

## What it holds

- **Block:** every paragraph, heading, to-do item, image or embed, each with an id. A page is a block that contains blocks.
- **Database:** a collection of pages sharing a set of **properties:** text, number, select, status, date, person, relation to another database, roll-up, formula, created and edited time and person, and a short readable id.
- **Views** of a database: table, board, timeline, calendar, list.
- **Synced block:** one block shown in several pages.
- **Comments** and page history.
- **Verified pages:** an owner marks a page as verified until a date, after which it shows as needing review.
- **Sharing** per page and per team space.

**Ask the tool what it holds:** search for the databases a connection can see, and read each one's properties. Those are the organization's own record types.

## The six things

A row in a database is the skeleton with a content model the team wrote: an id, a status, an assigned person, dates, relations, and a page of free text. Kind is the database it sits in ("Decisions", "Meeting notes", "Tasks"). Created and edited times and people are automatic. A person property is an assignment; nothing records agreement. The verified mark is an owner standing behind a page, with an end date.

## Speak to it

Base `https://api.notion.com/v1/`, with a version header. `POST /search`; `GET /pages/<id>`; `GET /blocks/<id>/children`; a query call on a database with filters and sorts. A release in late 2025 put "data sources" under databases and changed some ids and paths, so check which version a workspace's integrations use.

Things an agent gets wrong: seeing nothing, because no page was shared with the connection; reading a page's properties and not its blocks, or the reverse; taking a property the assistant filled in for something a person wrote.

## Patterns frozen in

The skeleton sold bare, with documents attached. F14 (one person at a time), in how it spreads. The verified-until mark is F6 (nested clocks) applied to knowledge.

## Hollow use

- Elaborate templates, empty.
- A tasks database per team, none agreeing on what "done" means.
- Every status "not started".
- Machine-filled summaries nobody has checked.
- Verification dates long past.

## Without it

All of it.

## Probes

None. Not exercised here, on purpose.
