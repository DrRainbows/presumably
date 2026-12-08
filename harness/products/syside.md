# Syside

From Sensmetry, Vilnius. Two products: Syside Editor and Syside Automator.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 4, architecture and system models.
- **Memory for:** nothing of its own. Models are SysML version 2 text files in a Git repository.
- **Engine:** a parser and checker for the language, with evaluation of the expressions in a model.
- **Speak to it:** an extension for the VS Code editor, and a Python package that loads a model so scripts can query it.
- **Unlike its family:** it treats a system model exactly as programmers treat code: text in an editor, reviewed in pull requests, checked by scripts on every change.

## Made because

A small Lithuanian company saw that SysML version 2's textual notation made a model into text, and that software teams already had everything needed to manage text: editors with checking as you type, version control, review and automated checks. It built the missing pieces for the language and sells the scripting part.

## What it holds

- **Editor:** highlighting, completion, navigation and error messages for `.sysml` and `.kerml` files, and diagrams drawn from the text.
- **Automator:** a licensed Python package that loads a set of files into a model in memory, lets a script walk elements by type, read attributes, evaluate values and write reports. It is meant to run in the automated checks of a repository.
- The company also publishes an open package manager for sharing SysML version 2 libraries.

## The six things

Everything comes from Git: who, when, the review of each change through a pull request, and who may read. This is more than most servers in the family record about approval, because a merged pull request names its reviewer.

## Speak to it

Read the text files directly for most questions. For anything that needs the language's meaning (what a name resolves to, what a value evaluates to), load the model with the Python package. Its exact calls are not recalled reliably.

## Patterns frozen in

E12 (a second pair of eyes) and D9 (let a machine make the check that recurs), borrowed whole from software practice and applied to a design.

## Hollow use

- Pull requests on models approved without reading, as with code.
- Checks that only confirm the text parses.

## Without it

A conforming parser is needed. The rest is Git and review, which exist anyway.

## Probes

None. Not installed here.
