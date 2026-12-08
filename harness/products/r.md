# R

A language for statistics. Open source.

## Status

Recalled on 2026-11-26; known in outline. Not checked; it is not installed here.

## At a glance

- **Family:** 20, finding out (designing experiments and statistics).
- **Memory for:** nothing of its own. Scripts, data and results are files.
- **Engine:** statistics of nearly every kind, through some twenty thousand contributed packages kept in a central archive that tests them daily.
- **Speak to it:** `Rscript <file>` runs a script. In a session, `sessionInfo()` prints the exact versions of everything loaded.
- **Unlike its family:** written by statisticians for statisticians, from 1993, and free. A new method usually appears here first.

## With this theory

It has a value for "not known", written `NA`, and it will not let one be ignored quietly. The mean of a set of numbers with one unknown among them is unknown, until the user says in so many words to leave the unknown out.

## Things an agent gets wrong

- Counting from zero. Its positions start at one.
- Reporting a result without the versions that produced it. Put the output of `sessionInfo()` with every analysis.

## Same thing elsewhere

[R Markdown](r-markdown.md) and [Quarto](quarto.md) weave its results into documents.

## Patterns frozen in

G9 (unknown is a value), enforced by the language.

## Probes

None. Not installed here.
