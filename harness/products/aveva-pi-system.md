# AVEVA PI System

Earlier OSIsoft PI. Usually just "PI".

## Status

Recalled on 2026-11-26; known in outline. Not checked against a system. Every address below is a lead.

## At a glance

- **Family:** 8, making (plant control and data), 13, operating and sustaining, and 18, integration and data.
- **Memory for:** the history of every measurement in a plant, pipeline or power grid, kept for decades. Millions of tags.
- **Engine:** collection through interfaces to hundreds of kinds of system, compression of what is stored, calculations, and detection of named periods.
- **Speak to it:** a REST interface, queries in the style of SQL, a spreadsheet add-in that most engineers use, and programming libraries.
- **Unlike its family:** the most widely used plant historian, sold since 1980. Its buyer paid about five billion dollars for it in 2021, which says how hard such a record is to replace.

## What it holds

- **Points:** one per measurement, with a name, a type, units, and settings for how it is stored.
- **Values:** a time, a value and a status for each stored sample.
- **An asset tree:** plants, units and equipment made from templates, whose attributes refer to points, formulas or table entries.
- **Event frames:** named periods with a start and an end, such as a batch, a stoppage or a start-up.

**Ask the tool what it holds:** walk the asset tree, and read a point's attributes.

## Speak to it

- `https://<server>/piwebapi/` is the root of the REST interface.
- `/points?path=\\<server>\<tag>` finds a point and returns its identifier.
- `/streams/<id>/recorded?startTime=*-1d` returns the stored samples; `/interpolated` returns values at even intervals; `/summary` returns statistics.

Things an agent gets wrong:

- **Taking stored values for every reading.** A reading is stored only when it departs by more than a set amount from the line through its neighbours. The value "at 10:00" is usually an interpolation.
- **Averaging stored samples.** They are unevenly spaced. Ask for a time-weighted summary.
- **Reading a status word as a number.** "Shutdown", "Bad Input" and "I/O Timeout" are stored in the same stream as the values.
- **Taking a point's name as its meaning.** The asset tree says what a point measures; names are often cryptic codes decades old.

## The six things

Reports only. The time comes from the source. The set point a measurement should match is another point, if it is stored at all.

## Same thing elsewhere

The control system keeps its own short history. Copies of this history are made into data stores for analysis, and those copies may be coarser.

## Patterns frozen in

C14 (the product keeps reporting), D5 (watch the process, not only the part), G9 (unknown is a value).

## Without it

Any store of values over time can hold the same. What this adds is the interfaces, the decades already kept, and the trust of operators.

## Probes

None. Not installed here.
