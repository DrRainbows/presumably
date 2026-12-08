# PowerPoint

From Microsoft.

## Status

Recalled on 2026-11-26; known well. PowerPoint is installed on this machine and was not exercised for this file. Every file path below is a lead.

## At a glance

- **Family:** 16, speech.
- **Memory for:** slides: the briefing, the status report, the design review package, the proposal.
- **Engine:** none.
- **Speak to it:** the file. A `.pptx` is a zip archive of XML, and open libraries read it.
- **Unlike its family:** it is the form in which reports travel upward and decisions are asked for. In many engineering organizations the slide deck is the record of a design review, and sometimes of the design.

## Made because

Released in 1987 to let managers make their own overhead transparencies and 35 mm slides without a graphics department. It was bought by Microsoft within months. A room looking at one screen is the oldest way for a group to agree it is talking about the same thing, and this made the screen cheap.

## What it holds

- **Slides,** each a set of shapes: titles, text boxes, pictures, tables, charts.
- **Speaker notes,** under each slide. The real message is often there.
- **Hidden slides** and "backup" slides, where the data is.
- **Charts** carry their numbers in a small workbook embedded in the file, which may hold more than the chart shows.
- **Comments.**
- **In the file:** `ppt/slides/slideN.xml`, `ppt/notesSlides/`, and the embedded workbooks.

## The six things

A slide has none. Who made this claim, as of when, and on what basis are present only if the author wrote a date on the title slide and a source line at the foot. A coloured circle for status is a report with its basis removed.

## Speak to it

Read the slide XML or use a library, then read the notes and the hidden slides as well.

Things an agent gets wrong:

- Taking shapes in the order they are stored, which is the order they were drawn, not the order a reader sees.
- Missing text that is inside a picture.
- Reading red, yellow and green fills as decoration when they are the content.
- Treating the deck as current. It is true as of the meeting it was made for.

## Same thing elsewhere

Every number and every diagram on a slide was copied from somewhere, and the link back was cut at the moment of copying.

## Patterns frozen in

F5 (one picture everyone can see), which is its real strength. E10 (bad news travels slowly upward) and E11 (the record serves the reader with power), which are its usual weakness: the fewer the words on a slide, the less of the basis survives. An accident investigation board once pointed at a single slide on which the decisive uncertainty sat several levels down a list of nested phrases, under a reassuring title.

## Hollow use

- Status slides that are green until they are red.
- The same slide forwarded up three levels, a little milder each time.
- A deck of sixty slides for a thirty-minute meeting.
- A design review whose only record is the deck and a list of actions.

## Used for what it was not made for

The report itself, read at a desk and never presented. Drawing. The system architecture. The engineering record.

## Without it

All of it. A group agreeing by looking at one picture is what stays, and any picture will do.

## Probes

None. Not exercised here.
