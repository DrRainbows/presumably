# Sphinx

## Status

Recalled on 2026-11-26; known in outline. `sphinx-build` 8.2.3 is installed on this machine, and the probes below confirm the command and its builder option. No documentation was built for this file.

## At a glance

- **Family:** 16, speech (published documentation). Open source.
- **Memory for:** documentation as text files with cross-references, built into a website, a PDF or other forms.
- **Engine:** resolution of references by name, within a project and across projects; and builders that check the documentation as well as render it.
- **Speak to it:** the text files and the `sphinx-build` command.
- **Unlike its family:** it can test its own contents. One builder follows every external link and reports the dead ones. Another runs the code examples in the pages and fails if their output has changed.

## Made because

Written in 2008 for the Python language's own documentation, and adopted by most of that ecosystem and by large technical projects elsewhere. Its extension for requirements is described under [Sphinx-Needs](sphinx-needs.md).

## What it holds

- **Source files** in reStructuredText or Markdown, with directives and roles.
- **`conf.py`:** the project's settings and extensions.
- **An inventory** of every named object in the built documentation, which other projects use to link to it by name.

## The six things

From version control: who and when. A cross-reference is a pointer by name that the build verifies.

## Speak to it

`sphinx-build -b html <source folder> <output folder>` builds pages. `-b linkcheck` checks external links. `-b doctest` runs the examples. `-W` turns warnings into failures, so a broken reference stops the build.

## Patterns frozen in

D9 (let a machine make the check that recurs), for documentation going stale.

## Hollow use

Warnings by the hundred in every build, unread. Link checking never run.

## Without it

The text is a plain record. Checking that references and examples still hold is computation worth keeping.

## Probes

```probes
sphinx-build --version => sphinx-build
sphinx-build --help => --builder
```
