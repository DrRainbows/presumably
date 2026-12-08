# M-Files

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every address below is a lead.

## At a glance

- **Family:** 6, product data, configuration and change (document control).
- **Memory for:** documents and other business objects, organized by what each one is and what it relates to, with versions, workflow states and permissions.
- **Engine:** views that are saved searches; permissions computed from an object's properties.
- **Speak to it:** a REST interface, and a virtual drive on Windows.
- **Unlike its family:** there are no folders. A document has a class and properties (this customer, that project, this contract), and it appears in every view whose conditions it meets. Who may see it follows from those same properties.

## Made because

A Finnish company released it in 2005 on one argument: a folder forces a single answer to "where does this go", people answer differently, and so documents are saved several times or lost. Storing what a document is, and letting each person look by whichever property they think of first, removes the question. Mid-sized firms in professional services, building and manufacturing use it, often for quality documents.

## What it holds

- **Objects** of types: documents, and whatever else is configured (customers, projects, contracts, employees). Each has a class, properties, and relationships to other objects.
- **Identity:** an object type, an id and a version.
- **Version history** from every check-in.
- **Workflows** with states and moves, and optional electronic signatures on a move.
- **Views:** named conditions. A document can be seen in many.
- **Connections** to outside stores (shared drives, other document systems), whose content it indexes and shows without moving it.

**Ask the tool what it holds:** the structure addresses list the classes, properties, object types and workflows as configured.

## The six things

"What it answers" is unusually explicit, as relationships to the project, customer or contract. "Who may read" is derived from them.

## Speak to it

Base `https://<host>/REST/`. Get a token from `server/authenticationtokens` and send it as `X-Authentication`. `objects?q=<text>` searches; `objects/<type>/<id>/latest` reads one; `structure/classes`, `structure/properties` and `structure/workflows` describe the vault.

## Patterns frozen in

G8 (point, do not copy): one document, reached by many routes. It is also a direct answer to G11, the folder being the nearest form for filing.

## Hollow use

- The "document" class used for everything, with one property filled.
- Imported folder trees kept as a property called "old path", which becomes how people search.

## Without it

All of it. An assistant that reads content does not need a person to have classified it.

## Probes

None. Not installed here.
