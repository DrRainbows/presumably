# FileMaker

From Claris, a subsidiary of Apple.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every address below is a lead.

## At a glance

- **Family:** 7, planning and tracking work (the skeleton sold bare).
- **Memory for:** a custom database in a file: tables, the screens laid out over them, and scripts.
- **Engine:** calculation and summary fields; scripts.
- **Speak to it:** when hosted on its server, a REST interface that reads records through a named layout, and an OData interface. The whole design can be exported as a document.
- **Unlike its family:** the oldest of its kind, from 1985. Millions of small businesses, laboratories and departments run on a database one person built in it, sometimes twenty years ago.

## Made because

It gave people who were not programmers a database they could design by drawing its screens. A laboratory's sample log, a studio's job list, a workshop's parts inventory: each was built by whoever needed it, and many became critical.

## What it holds

Tables and fields; layouts; scripts; relationships; accounts with privilege sets; and container fields that hold files, pictures and signatures inside a record. On a phone or tablet it captures barcodes, photographs and signatures in the field.

**Ask the tool what it holds:** the design report, or a saved copy as XML, describes every table, field, layout and script.

## The six things

Whatever its builder thought of. Creation and modification stamps are fields the builder may or may not have added.

## Speak to it

Log in to `https://<host>/fmi/data/vLatest/databases/<database>/sessions` for a token, then `GET /layouts/<layout>/records`. What comes back is the set of fields on that layout, no more, so the layout chosen decides what can be read.

## Patterns frozen in

F11 (a person carries it between the tools), at the scale of a whole application: the person who built it is its documentation.

## Hollow use

Not hollow: these are usually used hard. The risk is the opposite: a critical record that one person understands.

## Without it

All of it.

## Probes

None. Not installed here.
