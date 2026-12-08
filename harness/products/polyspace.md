# Polyspace

From MathWorks. Two main products: Code Prover and Bug Finder.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Command names below are leads.

## At a glance

- **Family:** 10, checking (software for certified code; analysis and proof).
- **Memory for:** for each operation in C, C++ or Ada code that could fail at run time, whether it has been proven safe, proven faulty, or not decided; and the review of each finding.
- **Engine:** in Code Prover, a mathematical analysis that considers every possible value of every variable, so a "safe" verdict is a proof. Bug Finder is a faster checker of defects and coding rules that proves nothing.
- **Speak to it:** command-line programs for analysis and for exporting results, and a web server for review.
- **Unlike its family:** four colours. Green: proven never to fail. Red: proven to fail. Grey: can never be reached. Orange: not proven either way.

## Made because

After a European rocket was lost in 1996 to an arithmetic overflow in its software, the analysis technique used in the investigation was turned into a product by a French company in 1999. MathWorks bought it in 2007 to stand beside its code generator for control software.

## What it holds

- **A check** for each risky operation (a division, an array access, a pointer use, an arithmetic result), with its colour.
- **The assumptions** of the analysis: the ranges of inputs, and how functions outside the analysed code are assumed to behave.
- **Review information** on each finding: a status (to investigate, to fix, justified, no action planned, not a defect, and others), a severity and a comment. A justification can also be written as a comment in the code.
- **Coding rule violations** from Bug Finder.

## The six things

A green check is a report with a stated basis: proven, given these assumptions. The assumptions are asks on the rest of the system, and they are listed.

## Exits

Red is fixed, or the assumptions are corrected. Orange is investigated and then fixed or **justified** with a reason, which is the accepted difference. Orange left alone is unknown, and counted as such.

## Patterns frozen in

G9 (unknown is a value), as a colour of its own.

## Hollow use

- Oranges justified in bulk with one phrase.
- Input ranges assumed narrower than they are, which turns orange to green on paper.

## Without it

The findings and their review fit a plain record. The proof needs the analysis, and a tool the certifier accepts.

## Probes

None. Not installed here.
