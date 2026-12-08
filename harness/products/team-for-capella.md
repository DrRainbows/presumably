# Team for Capella

From Obeo. A paid add-on to [Capella](capella.md).

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 4, architecture and system models.
- **Memory for:** one Capella model held on a server so several people can edit it at once.
- **Engine:** locks on single elements while someone edits them, and live updates to everyone else's screen.
- **Speak to it:** through the Capella client connected to the server, and through importer and exporter tools that move a model between the server and local files.
- **Unlike its family:** it adds nothing to what a model says. It solves the one problem of several people working in a model whose files do not merge well.

## Made because

Capella's files are XML with diagrams, and two people editing the same model in Git get merges that are hard to resolve. Obeo sells a shared repository for those who would sooner pay than merge. It is also how Obeo funds its work on the open-source tool.

## What it holds

The same model as the files, in a database on the server. History on the server is limited, so the usual set-up exports the model to files on a schedule and commits them to Git. The Git repository then holds the real history, and each commit there is a snapshot and not one person's change.

## The six things

Who and when are weaker than with files in Git: the server shows who holds a lock now, and the scheduled export commits everyone's edits together under one account.

## Things an agent gets wrong

Reading the Git history of such a model as if each commit were an author's change. Read the commit time as "no later than", and the author as the export job.

## Without it

All of it, once model files merge cleanly or the model is text.

## Probes

None. Not installed here.
