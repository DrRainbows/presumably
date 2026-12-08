# The OMG pilot implementation of SysML version 2

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every command below is a lead.

## At a glance

- **Family:** 4, architecture and system models. Open source.
- **Memory for:** the reference tools written by the people who wrote the standard, and the standard's own model libraries.
- **Engine:** a parser and checker for the textual notation, and a server that implements the standard interface.
- **Speak to it:** a notebook kernel (type SysML into a Jupyter cell), an Eclipse editor, and the server's web interface.
- **Unlike its family:** it exists to prove the language can be implemented. It is the arbiter when two tools disagree about what a piece of text means.

## Made because

The team that submitted SysML version 2 to the Object Management Group built a working implementation alongside the specification from 2018, with monthly public releases, so that the language was tested as it was designed. The repositories are public under the name Systems-Modeling.

## What it holds

- **The model libraries:** the kernel, the systems library, and domain libraries for quantities and units (ISQ, SI), geometry, analysis, cause and effect, and requirement derivation. Every conforming tool ships the same files.
- **An editor and checker** for `.sysml` and `.kerml` text.
- **A notebook kernel** with commands that start with `%`: list what is defined, show an element, draw it, publish a package to a server.
- **A server** for the standard interface, storing projects, commits and elements.
- **A cookbook** of worked examples of calling the interface from Python.

## Speak to it

The standard interface, which this server defined in practice:

| To do this | Call |
|---|---|
| Projects | `GET /projects` |
| Commits of a project | `GET /projects/<id>/commits` |
| Elements at a commit | `GET /projects/<id>/commits/<commit>/elements` |
| One element | `GET /projects/<id>/commits/<commit>/elements/<element id>` |
| Top-level elements | `GET /projects/<id>/commits/<commit>/roots` |
| Relationships of an element | `GET .../elements/<element id>/relationships` |

Queries by property are posted as a small JSON document; the exact form is in the cookbook and is not recalled reliably. In a notebook, `%publish <package>` sends a package to a server and `%viz` draws one.

## Used for what it was not made for

Production modelling. It was built as a proof and has no access control and little tooling for teams.

## Without it

A conforming parser and the libraries are needed by anything that reads SysML version 2 with certainty. They are public.

## Probes

None. Not installed here. It needs Java, and Jupyter for the kernel.
