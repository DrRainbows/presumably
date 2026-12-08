# PlantUML

## Status

Recalled on 2026-11-26; known well. Not checked against the product. Every command below is a lead.

## At a glance

- **Family:** 4, architecture and system models, as a diagram written as text. Open source.
- **Memory for:** one diagram as text, in its own file or inside documentation.
- **Engine:** automatic layout, mostly by the Graphviz program.
- **Speak to it:** a Java program run from the command line, or one of many plug-ins that call it.
- **Unlike its family:** older and stricter than Mermaid, with fuller UML and a way to include shared files, so teams build libraries of common elements and styles.

## Made because

Arnaud Roques wrote it in 2009 so that UML diagrams could be typed, compared and kept in version control. It is built into many documentation tools, and other tools use it as their drawing layer, including the SysML version 2 pilot implementation and Sphinx-Needs.

## What it holds

Text between `@startuml` and `@enduml`:

    @startuml
    component Pump
    database Tank
    Pump --> Tank : flow
    @enduml

Kinds: sequence, class, component, state, activity, use case, deployment, object and timing diagrams, and beyond UML: Gantt charts, mind maps, work breakdowns, network diagrams, and drawings of JSON and YAML data. `!include` pulls in another file, and a preprocessor gives variables and procedures. A widely used include library draws C4 diagrams.

## Speak to it

- `java -jar plantuml.jar <file>` writes a picture beside the file; `-tsvg` chooses the format; `-pipe` reads from standard input; `-checkonly` checks syntax without drawing.
- Most diagram kinds need Graphviz installed.

Things an agent gets wrong: **sending the text to the public server.** Many plug-ins draw by putting the whole diagram, encoded, into a web address on plantuml.com. For anything not public, run the program locally or point the plug-in at a private server.

## Used for what it was not made for

As [Mermaid](mermaid.md): standing in for a model. Includes let a team share definitions, which goes part of the way.

## Without it

All of it, though something must still do layout.

## Probes

None. Not installed here. It needs Java; the first probe would be `java -jar plantuml.jar -version`.
