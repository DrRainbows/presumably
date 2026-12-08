# 4. Architecture and system models

## Status

Recalled on 2026-11-26 from the assistant's memory of the family. Two members are installed in this project (Papyrus and SysON) and their files say what was seen. Nothing else here was checked.

## At a glance

- **Memory for:** the design of a thing before it exists, at the level of its parts: what the parts are, what connects them, what each does and in which states, and which ask each part answers.
- **Its part of the loop:** the promise. A design says how the asks will be met, and by dividing the thing into parts it makes the asks one level down (pattern C2). It also holds the agreements at each cut between parts (pattern B2). Reports (analysis and test results) are mostly elsewhere.
- **Engine:** several real ones, unevenly spread: one element shown in many views, so a change made once appears everywhere; checks against the rules of the modelling language; running the behaviour; solving the equations; timing and budget analysis; physics, in the mission-level tools.
- **Who uses them:** systems engineers and architects in defense, aerospace, road vehicles, rail and medical devices. Software architects use the lighter members. Everyone else draws boxes in a drawing tool or on slides.
- **Read this file when:** a model, a block diagram or an interface description is in play, in any tool.

## Made because

A system outgrows one head, so it is cut into parts that separate teams can hold (pattern B1), and then the cuts have to be agreed. For decades the agreement lived in block diagrams and interface documents, and the same interface was drawn in ten places that drifted apart. A model answers that with one definition of each thing and many views drawn from it.

The notation came from software (UML, 1997) and was adapted for systems (SysML, 2007). Buyers arrived when customers began to require a model as a deliverable, most visibly the United States Department of Defense's digital engineering strategy of 2018. SysML version 2, adopted in 2023 and finalized in 2025, adds two things an assistant can use directly: a textual notation, so a model is readable text, and a standard interface for reading a model from any tool that implements it.

## What these tools hold

- **Elements:** parts or blocks, as a definition and as uses of the definition; ports and interfaces; connections and what flows over them; functions or actions; states and transitions; use cases; constraints and equations; values with units; packages.
- **Relations to asks:** satisfy, verify, derive, refine, allocate. The requirements themselves are usually copies from a requirements tool.
- **Diagrams:** views onto elements. A diagram is not the model. Removing a box from a diagram does not remove the element, and an element may be on no diagram at all.
- **Two names per element:** a permanent id, and a path made of names (`Vehicle::Chassis::frontAxle`) that changes whenever anything on it is renamed or moved.
- **Local extensions:** every company adds its own kinds of element and its own properties (profiles, stereotypes, metadata). Much of what matters is in these.
- **Versions:** either files under version control, which merge badly, or a server that holds the model with locks, commits and branches.

**Ask the tool what it holds.** Count elements by type, list the top-level packages, and list the extensions applied. That tells more than any diagram.

## The six things

| Thing | In this family |
|---|---|
| Kind (ask, promise, report) | Not marked. A block may be a decision already made, a constraint someone imposed, or a guess. An interface definition is an ask on both sides of a cut. Results come back into the model rarely; SysML version 2 has verification cases with verdicts. |
| Who, and with what authority | The commit, or on a server the last editor of each element. Who agreed to an interface, and whether they could, is not held, except as a local status property. |
| When | Commit and edit times. From when a design applies, to which unit, is in the product data system. |
| Basis | A rationale note by habit. Links to trade studies by habit. Mostly absent. |
| What it answers | Satisfy, refine and allocate relations. With family 3, the strongest chain there is. |
| Who may read | By project or package on a server. The whole file otherwise. |

## Exits

A model has no states for a mismatch. It has validation messages, and nothing records what was decided about one. A change is a commit or a merge. Open questions are kept in a tracker, or as notes on the diagram, or as values left empty. Formal change goes through the product data system (family 6).

## Speak to them

- **Version 1 tools** store a dialect of XMI and offer a programming interface in Java or COM, scripting inside the tool, and report templates. Exchange between vendors has never worked well: elements cross, diagrams mostly do not.
- **Version 2 tools** read and write the textual notation, which an agent can read and write directly, and many offer the standard interface: projects, commits, elements, relationships.
- **Drawing tools and diagram-as-text tools** hold a picture. Their files can still be read as a graph of boxes, lines and labels.

Things an agent gets wrong in any member:

- Reading the diagrams and calling it the model.
- Quoting the path of names as if it were permanent.
- Missing the parts of a model that live in other files or projects and are only referred to.
- Ignoring the local extensions, where the company's own meaning is.

## Same thing elsewhere

One part of the product commonly exists as all of these:

| Where | As what |
|---|---|
| the system model | a block or part |
| CAD | an assembly |
| the product data system | an item in a bill of materials |
| the requirements tool | the title of a specification |
| the interface document | a section, and a table of signals or loads |
| the schedule and the cost accounts | a work breakdown element |
| a simulation | a subsystem block |
| the organization chart | a team (pattern B4) |

What crosses: requirements by ReqIF or a vendor's connector; simulation units by FMI; version 2 models by the standard interface or as text. The most common crossing by far is a screenshot of a diagram pasted into a slide or a document, after which the picture and the model part ways.

## Patterns frozen in

B1 (split it until one head can hold each piece), B2 (agree at the cut: ports and interfaces), C2 (a promise makes asks one level down: allocation), G2 and G8 (one definition, many views that point at it), C6 (which definition, which unit), C8 (budgets for what is conserved: roll-ups and constraint equations), C9 (try it early where it is cheap: running the model), C17 (template and choices: definition and use, variants), F5 (one picture everyone can see), G10 (a form is a theory: the language is a theory of what a system is).

The practice the family was made to carry: decide the cuts, and write down what each side of each cut owes the other, before detailed design starts; keep one definition of each thing; test the design against the asks by running or analysing the model while change is cheap; change the model first and draw the documents from it.

## Hollow use

Signs visible in the model:

- Elements that appear on exactly one diagram and are used nowhere else. Several elements with the same name. Ports and connections with no type. These are drawings made with a modelling tool.
- Requirements copied in once and never refreshed; one top-level block that "satisfies" every requirement.
- Structure with no behaviour, or behaviour that has never been run.
- Values with no units or no numbers; equations never solved.
- Bursts of edits in the week before each review and none between: the slides and documents are edited first and the model catches up.
- One person makes nearly every change, and the others send marked-up pictures.
- Counts of elements and diagrams reported as progress (pattern E8).
- Levels of the method all filled, each a renamed copy of the one above.

## Used for what it was not made for

Business process and enterprise maps, organization charts, plain drawing, a place to keep requirements, a generator of contract documents, test case lists.

## Frameworks and standards

- **ISO/IEC/IEEE 15288:** the processes of a system's life, from stakeholder needs to disposal. The shared vocabulary of the trade.
- **The NASA and INCOSE handbooks:** how those processes are done in practice (NASA SP-2016-6105 with NPR 7123.1; the INCOSE Systems Engineering Handbook).
- **The V-model:** decomposition down one side, integration and checking up the other, with each level's check planned when its ask is written (pattern C3).
- **Methods for using SysML:** MagicGrid (from the makers of Cameo), OOSEM (INCOSE), Harmony (IBM, for Rhapsody), SYSMOD. Each says which diagrams to make in which order. **Arcadia** (Thales) is a method with its own language, implemented by Capella.
- **UAF,** the Unified Architecture Framework: the views a defense ministry asks for (strategy, operations, services, resources, personnel, security, projects, standards). It succeeds DoDAF and its British and NATO cousins.
- **C4:** four levels for drawing software (context, containers, components, code).
- **XMI:** how version 1 models are written to a file. **KerML:** the kernel language under SysML version 2. **The SysML v2 interface** (Systems Modeling API and Services): the standard calls for reading and writing a model in any tool.
- Also AADL (SAE AS5506) for embedded architectures with timing, AUTOSAR for vehicle software, and FMI for exchanging simulation units.

## Skip

Diagram layout, colours and styles, document templates, and most of each tool's menus. An agent needs elements, relations, the extensions applied, and the version history.

## Without it

The records fit a plain record: version 2's textual notation shows that a model is text. The engines are computation and can be written or called: checking against the language's rules, running behaviour, solving equations.

What would still be needed: at each cut, the people who own the two sides agreeing to it; one copy that every party accepts as the current design; and, for the mission-level tools, physics computed correctly from inputs someone stands behind.

## A member with no harness

Ask it, reading only:

1. Which language and version, and which extensions are applied?
2. The top-level packages.
3. Counts of elements by type.
4. The requirements, with what satisfies and verifies each.
5. The parts, with their ports and interfaces.
6. How it is versioned, and who else is editing.

Read elements and relations. Use diagrams only to learn which elements someone thought belonged together.
