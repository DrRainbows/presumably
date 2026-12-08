# Miro

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every address below is a lead.

## At a glance

- **Family:** 16, speech (whiteboards), and 4, as a drawing tool used for modelling.
- **Memory for:** boards without edges, holding sticky notes, shapes, lines, frames, pictures and embedded documents, placed by many people at once.
- **Engine:** none on the content. Its assistant groups notes by theme and turns a cluster into a diagram or a document.
- **Speak to it:** a REST interface that returns a board's items; and an export of sticky notes as a table.
- **Unlike its family:** it replaced the meeting-room wall when meetings went remote. It is the usual place for workshops and for the large planning sessions of scaled agile programs, where teams lay out a quarter's work and its dependencies on one board.

## Made because

Started in Russia in 2011 and later based in Amsterdam and San Francisco. A whiteboard and a pack of sticky notes had no remote equivalent. When offices emptied in 2020 it grew to tens of millions of users.

## What it holds

- **Item:** a sticky note, shape, text, card, image, connector or frame, with an id, content, colour, position, size, creator and times.
- **Connector:** a line joined to two items.
- **Frame:** a named region, used as a slide or a section.
- **Card:** a note tied to an issue in a tracker, kept in step in both directions.
- **Comments,** votes and a timer for running a session.

## The six things

A sticky note has a creator and a time, though workshops often hide authors on purpose so that ideas are judged apart from rank. Kind is by colour, by a convention agreed in the room. What a note relates to is carried by where it sits: its neighbours and its cluster. That meaning is in the geometry and is lost in any export that lists notes without their positions.

## Speak to it

`https://api.miro.com/v2/boards/<id>/items`, optionally filtered by type, and `/connectors`. Read positions as well as text, and group by frame.

## Patterns frozen in

F5 (one picture everyone can see). What a workshop produces is the shared understanding of the people in it. The board is what is left over.

## Hollow use

- Boards from a workshop never opened again, their actions never moved to a tracker.
- A planning board kept current for a week after the event and stale for the rest of the quarter.

## Without it

A picture can be drawn from a record at any time. People arriving at agreement in front of one picture is what stays.

## Probes

None. Not exercised here.
