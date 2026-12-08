# 5. Detailed design and analysis

## Status

Recalled on 2026-11-26 from the assistant's memory of the family. MATLAB with Simulink, Visual Studio Code and Claude Code are installed on this machine, and their files say what was seen. Nothing else here was checked.

## At a glance

- **Memory for:** the design itself, in full detail: the shape of every part, every circuit, every line of code; and the predictions of how that design will behave, computed before it is built.
- **Its part of the loop:** the promise in its final form ("the part will be exactly this"), which on release becomes an ask on whoever makes it. And reports about the future: an analysis says what the thing will do under load, in flight, at temperature.
- **Engine:** this family is nearly all engine. Geometry kernels, constraint solvers, meshers and equation solvers, circuit simulators, compilers, integrators of motion, optimizers.
- **Who uses them:** design engineers, analysts in each discipline, software developers.
- **Read this file when:** a CAD model, a drawing, a schematic, source code, a simulation or an analysis result is in play.

## Made because

Drawing boards, slide rules and hand calculation limited what could be designed and how sure anyone could be before building it. Each engine here replaced a room of people: the finite element method (1950s and 1960s, from aircraft structures), circuit simulation (1970s), solid modelling (1980s), computed fluid flow (1980s onward). Each let a design be tried on a computer where trying it in metal was slow, costly or impossible (pattern C9).

The skeleton that every other family shares is almost absent here. A model file knows very little about who made it, why, or what it answers. That knowledge is in the product data system (family 6), in a written report, or in an engineer's head.

## What these tools hold

- **Geometry:** a part as a history of features (sketch, extrude, cut, fillet) that the program replays to produce a solid; an assembly as parts placed relative to each other; a drawing as views of a model with dimensions and tolerances. In newer practice the dimensions and tolerances are attached to the 3D model itself and there is no drawing.
- **Electronics:** a schematic (symbols and the nets joining them), a board layout, a list of components; for chips, a description of logic in a hardware language and the physical layout produced from it.
- **Code:** source files, in a repository.
- **An analysis model:** the geometry cut into elements or cells, material properties, loads, constraints, and the settings of the solver. Then results: stresses, temperatures, flows, trajectories.
- **A system simulation:** blocks or equations describing dynamics, run over time.
- **Budgets:** mass, power, link, propellant, pointing error, timing. Each is a sum over the parts that must stay under a limit. They are kept, more often than not, in a spreadsheet.

**Ask the tool what it holds.** For any model: the program and version that wrote it, its units, its coordinate system, and for an analysis, where each input came from.

## The six things

| Thing | In this family |
|---|---|
| Kind (ask, promise, report) | Not marked. A model is a promise about the design. A toleranced dimension on a released drawing is an ask. An analysis result is a report about the future, resting on assumptions. A simulation model is a claim about how the world behaves. |
| Who, and with what authority | The file's author, at most. Authority is on the drawing's signature block (drawn, checked, approved, with a signature per discipline) and on an analysis report's cover, both of which usually exist as PDFs elsewhere. |
| When | File dates. The revision is in the product data system. |
| Basis | For an analysis: the loads, the material data, the mesh, the solver and its version, and whether the method was ever compared with a test. These are in the model file as numbers without sources. Why a dimension has its value is recorded nowhere. |
| What it answers | Which requirement an analysis closes is in a table in a report. Which function a feature serves is in someone's head. |
| Who may read | Whoever has the file. Design and analysis data for aerospace and defense is export-controlled technical data. |

Two practices in this family treat basis as a field with consequences, and are worth copying. A mass estimate is tagged as estimated, calculated or measured, and carries a growth allowance that shrinks as it moves from one to the next. And a material's design strength is a statistical statement: the value that a stated share of samples will exceed, with a stated confidence.

## Exits

The mismatch here is a margin: the ratio of what the part can take to what it must, less one. When a margin is negative, the four exits are all in use:

| Exit | In practice |
|---|---|
| The report was wrong | refine the analysis, which was conservative; test |
| The thing gets fixed | redesign |
| The ask gets changed | lower the load, restrict the operating envelope |
| The difference is accepted | a waiver with a written rationale |

An analyst's report is also the usual basis on which a review board accepts a nonconforming part as it is.

## Speak to them

- **CAD:** each program's own file, readable only by that program and not by older versions of it. Between programs: STEP for exact geometry, and lighter formats for viewing. Neutral files lose the feature history and often the tolerances.
- **Structures:** the Nastran input deck is the common tongue: a text file of fixed-format "cards" for nodes, elements, properties, materials, constraints and loads.
- **Electronics:** fabrication files for boards; netlists; hardware description languages.
- **System simulation:** an exchange standard for packaged simulation units (FMI), and an equation-based modelling language (Modelica).
- **Scripting:** most members can be driven by a script or run without their screen.

Things an agent gets wrong:

- **Units.** Some solvers have none: the analyst must keep them consistent, and a mass entered in the wrong unit gives a plausible wrong answer.
- **Coordinate systems and signs.**
- Which governs when the model and the drawing disagree.
- Reading the peak value off a contour plot without checking whether it is real or an artefact of the mesh.
- Comparing two simulations that used different models of the physics.
- Taking results without the load case and constraint set they belong to.

## Same thing elsewhere

One part is a CAD model, a drawing, an item in the product data system, a mesh in a structural model, a different mesh in a thermal model, a row in the mass budget, and a block in the system model. A change to the CAD reaches the others by a person noticing.

## Patterns frozen in

C9 (try it early where it is cheap), C8 (budgets for what is conserved), D7 (accepting a difference spends margin), C12 (risk is a report about the future), C6 (which definition, which unit), C15 (everything is a version of something older: most parts start as a copy of an earlier one), B2 (agree at the cut: interface dimensions and signals), C10 (rigor in proportion to consequence: factors of safety).

The practice the family was made to carry: state what each analysis is meant to show before running it; record where every input came from; check the method against something known; carry margins and watch them shrink; keep each number's source and maturity with it; and have someone other than the analyst check the work.

## Hollow use

Signs visible in the files:

- **Geometry.** Sketches left under-defined. Models that fail when rebuilt. Imported "dumb" solids with no history. Tolerances from the title block's default on features that matter. Mass computed with a default density.
- **Analysis.** Coloured pictures with no check that the answer has stopped changing as the mesh is refined. Loads from a superseded revision. "Typical" material values where design values were required. Margins of exactly zero or a hair above. A model tuned to match one test and then called validated. An analysis dated after the design it justifies was released.
- **Code.** No tests. Comments that no longer describe the code. Code written by an assistant and merged unread.
- **Budgets.** A spreadsheet with typed numbers and no sources, updated before each review.

## Used for what it was not made for

Spreadsheets for stress checks, bolt calculations and every budget. CAD for laying out a factory or a slide. Analysis tools for marketing pictures. A numerical computing program as a database and a scheduler. Coding assistants for writing documents, including this one.

## Frameworks and standards

- **Geometry exchange:** STEP (ISO 10303), and lightweight viewing formats. **Dimensioning and tolerancing:** ASME Y14.5, and Y14.41 for tolerances carried on the 3D model.
- **Structures:** factors of safety by standard (for NASA, NASA-STD-5001), and published design values for metals with their statistical basis.
- **Mass properties:** the industry standard for growth allowance by maturity of the estimate.
- **Models and simulations:** NASA-STD-7009 and the engineering societies' guides to verification and validation, which ask how much a computed result can be trusted and on what evidence.
- **Electronics:** the board fabrication and assembly data formats, and the acceptability standards they are built to.
- **Software for flight and safety:** DO-178C, MISRA, and the NASA software engineering requirements.
- **Simulation exchange:** FMI, Modelica.
- **Orbit and trajectory data:** the space data standards for exchanging orbits, and the two-line element set.
- **Kept in the office suite:** mass, power and link budgets, nearly everywhere. See [Excel](../products/excel.md).

## Skip

Rendering, animation, most of each program's menus. An agent needs the model's inputs, its units, its version, and its results with their load cases.

## Without it

Less goes here than anywhere else, because this family is engines. A geometry kernel is decades of work. A solver has to be right, and shown to be right. An assistant can call these, and should not expect to replace them by reasoning.

The record around them does fit a plain record: who ran what, on which inputs, to answer which requirement, with what margin. That is the part these tools do not keep today.

What would still be needed: physics computed correctly by codes checked against tests; measured data to anchor the models; the designer's reasons; and the signature of the engineer who answers for the design.

## A member with no harness

Ask it, reading only:

1. Which program and version wrote this file, and what neutral form can it export?
2. Its units and coordinate system.
3. For an analysis: the loads, materials, constraints and mesh, and where each came from.
4. Which result answers which requirement, and with what margin.
5. Whether the method has been compared with a test.
6. Who checked it.
