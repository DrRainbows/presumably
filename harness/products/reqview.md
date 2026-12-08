# ReqView

From Eccam, Prague.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 3, needs and requirements.
- **Memory for:** requirements documents kept as JSON files, with attributes, links and comments, on a shared folder or under Git or Subversion.
- **Engine:** as the family, small: link checks, coverage, comparison with an earlier version.
- **Speak to it:** read the files. They are JSON. A desktop program and a browser version edit them.
- **Unlike its family:** no server. A project is a folder. History and review come from whatever version control the team already uses.

## Made because

A small Czech company built a table editor that looks like DOORS and stores plain files, for small and mid-sized teams in car, medical and aerospace supply chains who need traceability for an audit and have no one to run a database. It sells on low cost, on working offline, and on templates for the safety standards.

## What it holds

- **Project folder > documents.** Each document is a tree of objects with an id made of the document's prefix and a number (`SRS-12`), a text, and custom attributes defined in the project.
- **Links** with types, between objects in any document of the project, and to objects in linked projects.
- **Comments and review status** per object; history, either inside the file or left to version control.
- Risk tables for failure mode analysis built from the same parts.
- In and out: ReqIF, Excel, Word, CSV, and HTML or PDF through templates.

**Ask the tool what it holds:** open the project's files. The attribute and link type definitions are in them.

## The six things

As for StrictDoc: who and when come from version control when the project is kept there; authority comes from nowhere.

## Speak to it

An agent reads the JSON directly and should not write it by hand unless it has first seen how the program orders and numbers objects. The exact layout of the folder was not checked.

## Without it

All of it.

## Probes

None. Not installed here.
