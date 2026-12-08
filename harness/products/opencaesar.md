# openCAESAR

Open source, from NASA's Jet Propulsion Laboratory.

## Status

Recalled on 2026-11-26; known thinly. Not checked against the software. It needs a Java build tool that is not installed here.

## At a glance

- **Family:** 18, integration and data (ontologies), and 4, architecture and system models.
- **Memory for:** a description of a system written in vocabularies that have exact logical meaning, kept as text files under version control.
- **Engine:** a small language for writing vocabularies and descriptions; a build that turns them into the web's ontology language, runs a reasoner to find contradictions, loads the result into a store, and runs queries that produce reports and documents.
- **Speak to it:** text files, an editor extension, and build commands.
- **Unlike its family:** it applies ontologies to systems engineering itself. Vocabularies define such terms as component, function, interface and requirement and the relations allowed between them. The engineers' description of their system is then checked by reasoning each time it is built, like a program by its compiler.

## With this theory

It is the nearest existing work to a record of systems engineering kept as checked statements in plain files. It covers the content of the statements. It leaves who, when and on what authority to version control.

## Patterns frozen in

G10 (a form is a theory), D9 (let a machine make the check that recurs), G7 (computed, not stored).

## Probes

None. Not installed here.
