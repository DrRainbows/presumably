# OpenMBEE

Open source, begun at NASA's Jet Propulsion Laboratory.

## Status

Recalled on 2026-11-26; known thinly. Not checked against the software. Its development has slowed; check before relying on it.

## At a glance

- **Family:** 18, integration and data (between engineering tools), and 4, architecture and system models.
- **Memory for:** the elements of a system model, kept in a server with versions and branches, and documents built from them.
- **Engine:** a server that stores model elements as data behind a REST interface; a plugin that keeps a modelling tool in step with it; and a web editor for documents.
- **Unlike its family:** its idea is that a document is a view of the model. A value shown in a document is a reference to a model element. Someone who edits the value in the browser changes the model, and every other document that shows it.

## Patterns frozen in

G8 (point, do not copy), G7 (computed, not stored): the document is generated.

## Probes

None. Not installed here.
