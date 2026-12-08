# Docusaurus

From Meta's open-source group.

## Status

Recalled on 2026-11-26; known thinly. Not installed in this project, though Node.js is on this machine.

## At a glance

- **Family:** 16, speech (published documentation). Open source.
- **Memory for:** a documentation website built from Markdown files kept in the product's code repository.
- **Engine:** a site builder. It can freeze the documentation for each released version of the product.
- **Speak to it:** the files. `npm run build` builds the site.
- **Unlike its family:** versioned documentation is built in. A reader chooses the product version and sees the pages as they stood for that release.

## Made because

Released in 2017 so that open-source projects could have a decent documentation site without designing one. Because the pages sit in the repository, a change to the code and the change to its documentation can be reviewed together.

## What it holds

A `docs` folder of Markdown files with front matter; a file defining the sidebar; a folder of frozen copies per version; a configuration file.

## Patterns frozen in

C6 (which definition, as of when), for documentation: each release has its own.

## Probes

None. Not installed here.
