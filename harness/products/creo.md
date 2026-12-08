# Creo

From PTC. Called Pro/ENGINEER until 2010.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 5, detailed design and analysis (mechanical design).
- **Memory for:** parts as feature histories driven by dimensions, assemblies, and drawings.
- **Engine:** PTC's own geometry kernel, and the idea it introduced: a model defined by parameters, so that changing a dimension rebuilds the part.
- **Speak to it:** its own files (`.prt`, `.asm`, `.drw`), each save numbered; relations and family tables inside the model; a programming kit; neutral exports.
- **Unlike its family:** it invented the way all the others now work. It is paired with [Windchill](windchill.md) and is common in defense, heavy equipment and medical devices.

## Made because

Released in 1988 by a mathematician who had left the Soviet Union. Earlier CAD recorded geometry; this recorded how the geometry was derived, so a design could be changed by editing a number. Every competitor adopted the idea within a decade.

## What it holds

- **Features** in a model tree, each with dimensions.
- **Relations:** equations between dimensions, written by the designer. These hold real design intent ("this hole is always centred").
- **Family tables:** one model yielding many sizes of a part from a table of values.
- **Numbered versions** on disk (`bracket.prt.7`), a new one at each save.

## The six things

Relations and family tables are a rare place where part of the "why" is written into the model.

## Patterns frozen in

C17 (template and choices), as the family table. G7 (computed, not stored), for geometry.

## Without it

As the family.

## Probes

None. Not installed here.
