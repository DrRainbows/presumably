# Pandoc

## Status

Recalled on 2026-11-26; known in outline. Not installed on this machine. Every option below is a lead.

## At a glance

- **Family:** 16, speech (documents as text). Open source.
- **Memory for:** nothing. It converts documents from one format to another.
- **Engine:** a reader for some forty formats, a writer for some sixty, and one internal form of a document between them.
- **Speak to it:** the `pandoc` command line.
- **Unlike its family:** it is how an agent turns almost any document into text it can read, and text back into a document people expect.

## Made because

Written from 2006 by a philosophy professor who wanted to write in plain text and publish in whatever form a journal demanded. It became the plumbing under many documentation and publishing tools, including [Quarto](quarto.md).

## Speak to it

- A Word file to Markdown, keeping pictures: `pandoc <file>.docx -t gfm -o <file>.md --extract-media=media`.
- Keeping tracked changes and comments as marked spans: add `--track-changes=all`.
- Markdown to Word in a house style: `pandoc <file>.md -o <file>.docx --reference-doc=<template>.docx`.
- The internal form as JSON: `pandoc <file> -t json`.
- `pandoc --list-input-formats` and `--list-output-formats` say what the installed version reads and writes.

Things an agent gets wrong: expecting layout to survive. It carries structure and content. Page layout, exact fonts and floating boxes are lost.

## Without it

A language model can do rough conversions by reading. For exact, repeatable ones, a converter is still the right tool.

## Probes

None. Not installed here. It installs without an account; the first probe would be `pandoc --version`.
