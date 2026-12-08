# FreeCAD

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product: it is not installed on this machine.

## At a glance

- **Family:** 5, detailed design and analysis (mechanical design). Open source.
- **Memory for:** parametric parts, assemblies and drawings in one file per document.
- **Engine:** the open-source geometry kernel [Open CASCADE](open-cascade.md).
- **Speak to it:** Python, inside the program or from the command line with no screen. Its file is a zip archive with an XML description of every object.
- **Unlike its family:** free, and scriptable throughout. An agent can build, change and measure a part by writing Python, which no commercial program allows as openly.

## Made because

Started in 2002 by engineers who wanted a parametric modeller nobody could take away from them. It reached its version 1.0 in 2024, after fixing a long-standing fault in how features kept track of the faces they referred to.

## What it holds

A document of objects, each with properties: sketches, pads, pockets, placements. Workbenches for part design, assemblies, drawings, finite element set-up and tool paths. Its file (`.FCStd`) holds `Document.xml` and the stored shapes.

## Speak to it

`freecadcmd <script.py>` runs a script without the screen (recalled). Inside a script, `FreeCAD.openDocument(path)` returns the document, and each object's `Shape` gives volume, mass properties and bounding box.

## Without it

As the family, with one difference: the engine is open and can be called directly.

## Probes

None. Not installed here. It installs without an account.
