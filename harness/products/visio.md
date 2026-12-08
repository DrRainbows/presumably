# Visio

From Microsoft.

## Status

Recalled on 2026-11-26; known well. Not checked against the product. Every file path below is a lead.

## At a glance

- **Family:** 4, architecture and system models, as a drawing tool used for modelling.
- **Memory for:** pages of shapes, connectors and text. Each shape can also carry named data.
- **Engine:** formulas inside each shape that control its geometry and behaviour, and links from shapes to rows of external data.
- **Speak to it:** the file. A `.vsdx` is a zip of XML and gives up a full graph of shapes and connections.
- **Unlike its family:** it has no model. A box on one page and a box with the same name on another are unrelated. It is still where most block diagrams, network diagrams and process maps in most companies actually live.

## Made because

Shapeware, founded in Seattle in 1990, sold stencils of ready-made shapes that snapped together, so that people who were not draftsmen could make technical drawings. Microsoft bought the company in 2000. It comes with a company's Microsoft licence or close to it, everyone can open its output as a picture, and nobody has to learn a notation.

## What it holds

- **Document > pages > shapes.** A shape has an id unique on its page, a master it was dropped from (which says what kind of thing it is), text, position and size.
- **Connectors** are shapes glued at each end to another shape. The gluing is stored, so the picture is a real graph.
- **Shape data:** named values on a shape (an asset number, an owner, a status). Rarely filled, valuable when it is.
- **Layers, containers and callouts,** which group shapes.
- **Data links:** a shape tied to a row of a spreadsheet or database, with the values shown on the shape.

**Ask the tool what it holds:** unzip the file. `visio/pages/pageN.xml` lists each `Shape` with its `ID`, `Master` and `Text`, and a `Connects` section listing which connector is glued to which shape. `visio/masters/` names the masters.

## The six things

None held, beyond the file's author and dates. A diagram is usually a promise ("the system will look like this") or a report ("the network is like this"), and nothing in the file says which, as of when, or who agreed.

## Speak to it

- Read: unzip and parse, or use a library that does (a Python package named `vsdx` exists).
- Automate: its COM interface on Windows, or VBA inside it.
- Old `.vsd` files are a binary format and need the program or a converter.

## Same thing elsewhere

Nearly every Visio diagram is a second copy of something held better elsewhere, or held nowhere else at all: the network in the configuration database, the architecture in a model, the process in a procedure. Copies of the picture then spread into Word, PowerPoint and wikis.

## Patterns frozen in

F5 (one picture everyone can see) and G11 (the loop lands in the nearest form).

## Hollow use

- A diagram whose last edit is years older than the thing it shows.
- The same system drawn in several files that disagree.
- Lines that look connected and are not glued, so the picture cannot be read as a graph.

## Without it

All of it. A picture can be drawn from a record whenever it is wanted. The harder thing it does is social: a group agrees by pointing at one drawing.

## Probes

None. Not installed here.
