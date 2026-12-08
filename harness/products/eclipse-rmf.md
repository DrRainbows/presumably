# Eclipse RMF

The Requirements Modeling Framework. Its editor is called ProR.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 3, needs and requirements. Open source.
- **Memory for:** a ReqIF file, edited in place. Its data model is the exchange standard itself.
- **Engine:** none.
- **Speak to it:** open a `.reqif` file. From a program, read the XML, or use the framework as a Java library.
- **Unlike its family:** it is the exchange format made editable, and nothing more. The project has been quiet for years.

## Made because

It came out of German and European research projects around 2010, with ProR written by Michael Jastram at the University of Düsseldorf to connect requirements with formal models. The car industry had just agreed on ReqIF for passing requirements between maker and supplier, and there was no free tool that could open such a file.

## What it holds

Exactly what ReqIF defines:

- **SpecObject:** one requirement, with values for the attributes its type defines.
- **SpecType and AttributeDefinition:** the types and their attributes, with **DatatypeDefinitions** (string, integer, enumeration, rich text, date).
- **Specification:** a document, as a tree of **SpecHierarchy** nodes, each pointing at a SpecObject. One SpecObject can appear in several specifications.
- **SpecRelation:** a link between two SpecObjects, with its own type and attributes; **RelationGroup** collects them.
- Every element has an identifier and a last-change time. There is no history and no author.

## Speak to it

An agent rarely needs the tool. A `.reqif` file is XML and can be read directly; a `.reqifz` is a zip of it with attachments. Python packages exist for the purpose (`reqif`, by StrictDoc's author, is one). The thing to get right is that attribute names are whatever the exporting tool chose, so read the type definitions at the top of the file first.

## Used for what it was not made for

Looking inside a ReqIF file to see why an import into another tool went wrong.

## Without it

All of it.

## Probes

None. Not installed here.
