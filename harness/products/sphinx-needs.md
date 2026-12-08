# Sphinx-Needs

## Status

Recalled on 2026-11-26; known well. Not checked against the product, though it is open source and could be installed here and probed. Every option below is a lead.

## At a glance

- **Family:** 3, needs and requirements. Open source.
- **Memory for:** requirements, specifications, tests and any other typed item, written as blocks inside documentation that is built by Sphinx.
- **Engine:** filters written as Python expressions over all items, used for tables, diagrams, counts and for rules that fail the build.
- **Speak to it:** the text files, the Sphinx build, and a JSON file of every item that the build can write.
- **Unlike its family:** requirements live inside the project's documentation and source repository, and the build of the documentation is the check.

## Made because

Written from about 2016 by Daniel Woste, now at the German company useblocks, for car software teams who had moved their documentation into the code repository and wanted requirements there too, traced to code and tests and reviewed like code. The German car industry's software arms took it up as "docs as code".

## What it holds

- **A need:** a block in reStructuredText or Markdown such as

      .. req:: Braking distance
         :id: REQ_001
         :status: open
         :tags: safety
         :links: SPEC_014

         The vehicle shall ...

- **Types** are defined in the project's `conf.py` (`needs_types`): each gives the directive word, a title and an id prefix. A project can define any types.
- **Extra fields** (`needs_extra_options`) and **extra link types** with a name for each direction (`needs_extra_links`).
- **Views built at each build:** `needtable`, `needlist`, `needflow` (a diagram of links), `needpie`.
- **Rules:** `needs_warnings` and constraints, which can stop the build when a filter finds offenders, for instance requirements with no test.
- **`needs.json`:** every need with all its fields, written by the build. Other projects can import it, which is how needs cross repositories.

**Ask the tool what it holds:** read `conf.py` for the types, fields and link types, and build `needs.json` for the data.

## The six things

As StrictDoc. Kind is by type, and the project decides the types. Who and when come from Git. Status is free text unless the project restricts it.

## Speak to it

- Build the pages: `sphinx-build -b html <source folder> <output folder>`.
- Write only the data: `sphinx-build -b needs <source folder> <output folder>` gives `needs.json`.
- Filters are Python expressions over a need's fields: `type == "req" and status != "closed" and "safety" in tags`.

## Same thing elsewhere

As the family. Its add-ons bring in test results from the test runner's report files and link code by markers in comments, so the report can sit beside the ask in the built pages.

## Hollow use

- Rules that fail the build switched to warnings, then ignored.
- Links added to pass a rule.
- Status edited in the text with no review of the change.

## Without it

All of it. The build that fails when a rule is broken is a gate (pattern C7) run by a machine (pattern D9), and that is worth keeping.

## Probes

None yet. It installs with `pip install sphinx-needs`.
