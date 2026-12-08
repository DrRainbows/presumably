# Eclipse Papyrus

## Status

Recalled on 2026-11-26; known in outline. Installed in this project's lab (Papyrus SysML 1.6, release 2.3.0_M3). The lines marked (seen here) come from work in that lab around 2026-11-01, when a model was generated as files and opened in the tool; they were not run again for this file. The lab's model and scripts are not in the published copy.

## At a glance

- **Family:** 4, architecture and system models. Open source.
- **Memory for:** a UML or SysML version 1 model as three XML files.
- **Engine:** none to speak of in the base tool. An add-on runs behaviour.
- **Speak to it:** the files. There is no server and no command line for reading a model.
- **Unlike its family:** its model file is the plainest XMI there is, so a program can read it and even write it without the tool (seen here).

## Made because

The French atomic energy commission's software laboratory (CEA LIST) started it in 2008 so that industry would have an open tool for the standard notations, one that could be reshaped into a company's own modelling language. Large firms backed it for a while through a consortium. Its makers' effort has since moved toward SysML version 2 and [SysON](syson.md).

## What it holds

- **`<name>.uml`:** the model. Elements are nested XML with an `xmi:id` each.
- **`<name>.notation`:** the diagrams, as shapes and edges that point into the `.uml` file by id.
- **`<name>.di`:** which diagrams were open. It can be nearly empty.
- **Stereotypes are separate elements** at the end of the `.uml` file. A requirement is a class, plus a line such as `<Requirements:Requirement base_Class="<id of the class>" id="REQ-001" text="..."/>`. A block is a class plus a `Blocks:Block` line. Satisfy, verify and derive are abstractions with a stereotype line each.

**Ask the tool what it holds:** parse the `.uml` file with any XML library and count elements by `xmi:type`, then the stereotype lines by tag name.

## The six things

As the family for a file-based tool: who and when come from version control only. In this project there was none until 2026-11-26.

## Speak to it

- **Read:** parse the `.uml` file. A script in the lab does so and prints which requirements lack a satisfy or verify link, the interfaces, and what a change would touch (seen here).
- **Write:** another script in the lab writes all three files from Python and Papyrus opens the result with its diagrams (seen here). The diagram kinds that worked: `Class_Shape`, `Abstraction_Edge`, `Association_Edge`; composite structure diagrams with `Class_StructureCompartment`, `Property_Shape`, `Port_Shape`, `Connector_Edge`; activity diagrams with `Activity_Shape`, `ActivityPartition_Shape`, `ControlFlow_Edge`.
- **Start it:** from its own launcher. Opening a model from outside took a small plug-in written for the purpose, because the tool has no "open this file" argument (seen here).
- Driving its windows from a script works only by screenshots and clicks, and breaks when a window moves (seen here).

Things an agent gets wrong: looking for the stereotype as an attribute of the element; editing the `.uml` file and leaving the `.notation` file pointing at ids that no longer exist.

## Hollow use

As the family.

## Without it

All of it. This project's own scripts read the model, found its gaps and produced the requirements documents with the tool closed.

## Probes

None. The tool has no command that prints anything. A probe would have to be a script that parses a known model file.
