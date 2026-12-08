# LaTeX

## Status

Recalled on 2026-11-26; known well. A TeX distribution is installed on this machine (pdfTeX from TeX Live 2026, and Latexmk 4.87), and the probes below confirm the commands exist. No document was built for this file.

## At a glance

- **Family:** 16, speech (documents as text). Open source.
- **Memory for:** a document as plain text with marks for its structure, plus a separate file of the sources it cites.
- **Engine:** typesetting, especially of mathematics; numbering and cross-references worked out at each build.
- **Speak to it:** the text files, and a build command.
- **Unlike its family:** the document is source code. Sections, equations, figures and citations are referred to by names the author chooses, and their numbers are computed. It is the standard form for papers and theses in mathematics, physics, computing and much of engineering.

## Made because

Donald Knuth wrote the TeX typesetting program in 1978 because the typesetting of his own books had become ugly. Leslie Lamport added a layer in 1984 that let authors describe a document's structure and leave the layout to the system. Scientists adopted it because it set mathematics properly and because a plain text file could be mailed, kept and compared.

## What it holds

- **Source** (`.tex`): text with commands such as `\section{...}`, `\label{eq:mass}`, `\ref{eq:mass}`, `\cite{knuth1984}`.
- **A bibliography file** (`.bib`): one entry per source, each with a key, authors, title, year and where it was published.
- **Build products:** the PDF, and helper files that hold the resolved numbers and references.

## The six things

Who and when come from version control, where the text compares line by line. Basis is unusually well served: a citation is a typed, named pointer to a described source, and a build warns when a citation or a reference points at nothing.

## Speak to it

`latexmk -pdf <main file>` runs the typesetter as many times as needed to settle the references. The log names every undefined reference and citation.

Things an agent gets wrong: quoting an equation or section number from the source, where only the label exists; editing the helper files.

## Patterns frozen in

G3 and G8 (a name that does not change; point, do not copy), for everything inside a document. G4 (who said it, when, on what basis), through the bibliography.

## Without it

The source is a plain record already. Typesetting is computation.

## Probes

```probes
pdflatex --version => pdfTeX
latexmk --version => Latexmk
latexmk -h => -pdf
```
