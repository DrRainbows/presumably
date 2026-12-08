# IBM Rhapsody

Full name: IBM Engineering Systems Design Rhapsody.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every command below is a lead.

## At a glance

- **Family:** 4, architecture and system models.
- **Memory for:** a UML or SysML model of embedded software and systems, kept as many small files so it can go under version control.
- **Engine:** code generation. The model's state machines and structure become C, C++, Java or Ada, and the running program can be watched against the diagrams.
- **Speak to it:** a programming interface (COM and Java), a command-line program for builds, and files.
- **Unlike its family:** made for software that must run. The model is expected to execute, and for many teams the generated code is the product.

## Made because

David Harel invented statecharts in the 1980s while helping avionics engineers describe a system's modes, and co-founded I-Logix to sell tools for them. Rhapsody (1996) applied the idea to object-oriented embedded software. Car and defense electronics teams bought it because behaviour drawn as states could be run and tested before hardware existed, and then generated. Telelogic bought I-Logix in 2006 and IBM bought Telelogic in 2008.

## What it holds

- **Project:** a `.rpy` or `.rpyx` file and a folder of unit files beside it, one per package or element chosen as a unit.
- **Elements** with a permanent id. Statecharts, activities, classes or blocks, ports, sequence diagrams.
- **Properties:** thousands of settings in a hierarchy that control code generation and display. They can be set on the project, a profile, a package or one element, and the nearest one wins.
- **Components and configurations:** what to build, for which target, with which settings.
- **Requirements** are copies, usually brought from DOORS by its Gateway add-on, which is itself built on Reqtify.

## Speak to it

- The programming interface starts from the running application and walks project, packages and elements.
- `RhapsodyCL` runs builds, code generation and reports without the screen.
- Unit files are text, and comparing them is the job of its own diff and merge tool. Do not edit them by hand.
- Server versioning is through IBM's Jazz platform (Rhapsody Model Manager).

Things an agent gets wrong: explaining generated code without looking at the properties that shaped it; taking the requirement elements for the master copy.

## Hollow use

As the family, and its opposite: code edited by hand after generation, so the model no longer describes what runs.

## Without it

The records fit a plain record. Generating code from behaviour is computation that general tools can now do. What stays is the evidence a certifier accepts that the code matches the design.

## Probes

None. Not installed here. A trial needs an account with IBM.
