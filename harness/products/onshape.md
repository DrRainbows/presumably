# Onshape

Part of PTC since 2019.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every address below is a lead.

## At a glance

- **Family:** 5, detailed design and analysis (mechanical design).
- **Memory for:** CAD kept as data in a hosted database, with every change recorded, and with branches and merges.
- **Engine:** the Parasolid kernel, run on the vendor's servers. Several people can edit one model at the same moment.
- **Speak to it:** a REST interface, and a language for writing new feature types.
- **Unlike its family:** there are no files. A design lives at an address, as a document with a full history, the way a shared text document does. It needs no vault, because it is one.

## Made because

Founded in 2012 by the people who had founded SolidWorks. Files were the root of what they saw as CAD's troubles: copies, locks, lost versions, installations. Putting the model in a database and the program in a browser removed the file.

## What it holds

- **Document > workspaces** (branches) **and versions** (named, frozen points).
- **Elements** inside a document: part studios, assemblies, drawings, and any attached file.
- **Every edit,** kept as a step in the document's history, with who made it.
- **Releases:** a built-in approval of chosen versions of parts, with revision letters.
- **Comments** on the model.

## The six things

The best in the group on who and when: every change by every person is in the history, with no check-in needed. A release records who approved which version.

## Speak to it

`https://cad.onshape.com/api/` followed by a version number and paths for documents, part studios, assemblies and their metadata, with a key pair.

## Patterns frozen in

G5 (nothing erased) and C5 (freeze it, then change it on purpose), brought to geometry in the form software uses.

## Without it

As the family. The idea to keep: a design as data with a history, not a file with a name.

## Probes

None. It is a hosted service.
