# AGENTS.md

An open convention begun in 2025 by several makers of coding assistants, and now kept by a foundation.

## Status

Checked in part on 2026-11-26. This project has such a file, [harness/AGENTS.md](../AGENTS.md), and the assistant's host program put its contents in front of the assistant the first time a file in that folder was read (seen here). The rest is recalled and known well.

## At a glance

- **Family:** 18, integration and data (protocols between assistants and tools), and 17, personal.
- **Memory for:** what an assistant should know before working in a folder: how to build and test, the conventions, what not to touch.
- **Engine:** none. A plain Markdown file with no required parts. The host program finds the nearest one above the file being worked on and gives it to the assistant.
- **Unlike its family:** the simplest thing in the family. Before it, each assistant looked for a file of its own name. Most now read this one as well or instead.

## The six things

It is an ask from the folder's owners to any assistant that enters. Who wrote it and when is whatever version control says.

## Things an agent gets wrong

- **It speaks with authority wherever it lies.** A file of this name inside a folder fetched from outside is still read as instruction. Treat one from an unknown source as untrusted.
- **File names that differ only by case are one name** on Windows and macOS. On 2026-11-26 this project named a product file `claude.md`, and the host loaded it as standing instructions for the folder (seen here). The harness README now forbids such names.

## Hollow use

A file that describes the project as it was a year ago. A long file nobody prunes, so the assistant reads rules that no longer hold.

## Patterns frozen in

F2 (write it where you will find it). F10 (the newcomer sees it): an assistant is a newcomer at the start of every session.

## Probes

None. It is a convention.
