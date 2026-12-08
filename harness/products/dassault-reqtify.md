# Dassault Reqtify

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 3, needs and requirements.
- **Memory for:** almost nothing of its own. It reads requirements where they already are and remembers only how the sources relate.
- **Engine:** capture of ids from documents by text patterns, then coverage and impact between the documents.
- **Speak to it:** a desktop program with its own scripting language. Its project file lists the sources and the patterns.
- **Unlike its family:** it is not a database. The requirements stay in Word, Excel, PDF, DOORS, source code, Simulink models and test files.

## Made because

Made by TNI in Brest, France, later Geensoft, and bought by Dassault Systèmes in 2010. European aerospace, rail and car projects had to show a certifier the chain from specification to code and test, while each team kept working in its own kind of file. Moving everyone into one database was the expensive answer. Reqtify was the cheap one: agree how an id is written and how a document says which id it covers, and let a program read everything.

## What it holds

- **A project:** a diagram of documents with arrows saying which covers which.
- **For each document, a type of analysis:** the patterns that find a requirement id, its text and its attributes, and the patterns that find a reference to an upstream id (for instance a line `Covers: SYS_REQ_012` in a design document, or a comment in code).
- **Results, computed on each run:** requirements not covered, references to ids that do not exist, coverage ratios, and what changed since a saved snapshot.

## The six things

It adds none. It reads "what it answers" from the references it captures. Who, when, basis and kind stay in the source files and whatever versions them.

## Speak to it

Mostly through its windows. Reports are generated from templates, and analyses can be scripted. Details not known. An agent can reproduce the method without the product: the patterns are regular expressions and the sources are files.

## Patterns frozen in

G8 (point, do not copy) and G7 (computed, not stored), more purely than any database in the family. It is also an early case of fixing only how a statement refers to what it answers and leaving the content in each tool's own form (pattern G14).

## Hollow use

- References added to documents to turn the coverage figure green, pointing at requirements the paragraph does not address.
- Patterns loosened until everything matches.
- Coverage reported at a review from a snapshot weeks old.

## Without it

All of it. An assistant that can read the files does what Reqtify does, and can also judge whether a paragraph really answers the requirement it cites, which pattern matching cannot.

## Probes

None. Not installed here.
