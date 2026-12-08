# Capella

An Eclipse project. It implements the Arcadia method from Thales.

## Status

Recalled on 2026-11-26; known well. Not checked against the product. Every command below is a lead.

## At a glance

- **Family:** 4, architecture and system models. Open source.
- **Memory for:** an architecture worked out in four levels, each realizing the one above: what the users need to do, what the system must do, how it is organized logically, and how it is built physically.
- **Engine:** automatic carry-over of elements from one level to the next, with links kept between them; validation rules; functional chains traced through the architecture.
- **Speak to it:** the model files, a Python library that reads and writes them without the tool, and scripting inside the tool.
- **Unlike its family:** it is not SysML. The method is built into the tool: fixed levels, fixed kinds of diagram, a fixed order of work. People who follow the method need less training than SysML asks for.

## Made because

Thales, the French defense and aerospace electronics group, developed the Arcadia method and an in-house tool from about 2007, after finding that handing engineers a general modelling language did not produce architectures. It released the tool as open source in 2014 so that partners and suppliers could use it and others would share the cost. Rail, space and vehicle companies took it up. Obeo, which makes the diagram technology underneath, sells support and the multi-user server.

## What it holds

- **Levels:** Operational Analysis, System Analysis, Logical Architecture, Physical Architecture, and a product breakdown (EPBS).
- **In each level:** functions and the exchanges between them; components and the exchanges between those; the allocation of functions to components; functional chains (a path through functions that delivers a capability); scenarios; modes and states; a data model of what is exchanged.
- **Realization links** from each element to the one it refines in the level above.
- **Files:** `<name>.capella` (the model, XML), `<name>.aird` (the diagrams) and `<name>.afm` (which extensions are in use). Each element has a permanent id.
- **Diagram kinds have short codes** that people use in conversation: OAB, SAB, LAB, PAB (architecture at each level), SDFB, LDFB, PDFB (data flow), ES (exchange scenario), MSM (modes and states), CDB (classes).
- **Extensions ("viewpoints"):** requirements brought in by ReqIF, property values such as mass and cost, variant filtering.

**Ask the tool what it holds:** read the `.capella` file and count elements by type per level.

## The six things

As the family. The realization links make "what it answers" explicit between levels as well as toward requirements.

## Speak to it

- **Without the tool:** the open-source Python library `capellambse` (from Deutsche Bahn) loads a model from its `.aird` file and gives the levels as objects (`model.oa`, `model.sa`, `model.la`, `model.pa`), search by type and lookup by id. Recalled, not run.
- **Inside the tool:** Python scripting through an add-on (Python4Capella), and Word documents through another (M2Doc).
- **Validation and exports** can be run from the command line as Eclipse applications; the exact arguments are not known to the assistant.
- **Team work:** files in Git, merged with its model comparison tool, or the paid server ([Team for Capella](team-for-capella.md)).

## Same thing elsewhere

As the family. A common pairing is Capella for the architecture and a SysML tool or Simulink for detailed design below the physical level, joined by a one-way export.

## Hollow use

As the family, and particular to the levels:

- Operational Analysis empty, or holding the system's own functions under other names.
- Logical and Physical Architecture nearly identical, because the carry-over was run and nobody changed the result.
- No functional chains, so nothing says which functions together deliver anything.
- Component exchanges with no functional exchange allocated to them.

## Skip

The product breakdown level unless the team uses it; most extensions.

## Without it

As the family. The four questions the method asks in order (what do users need to do, what must the system do, how will it work, how will it be built) are a practice, and can be followed in any record.

## Probes

None. Not installed here. It is free to download, and `capellambse` installs with `pip`.
