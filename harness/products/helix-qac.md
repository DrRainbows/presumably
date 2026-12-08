# Helix QAC

From Perforce. Earlier QA·C and QA·C++, from Programming Research.

## Status

Recalled on 2026-11-26; known thinly. Not checked against the product.

## At a glance

- **Family:** 10, checking (static analysis).
- **Memory for:** every place where C or C++ code departs from a coding standard, and the recorded deviations that permit some of those departures.
- **Engine:** a very exact reading of the C and C++ language standards, finding code whose behaviour the standard leaves undefined or up to the compiler.
- **Speak to it:** a command-line program and a reporting dashboard.
- **Unlike its family:** the reference checker for the MISRA rules. People from the company that made it helped write those rules.

## Made because

A British firm founded in 1985 on the observation that C lets programmers write code whose meaning differs between compilers. When the car industry's software association published rules to forbid such code in 1998, a checker was needed, and suppliers have since had to show compliance to their customers.

## Exits

The MISRA process itself prescribes the fourth exit. A rule may be broken if a **deviation** is written: which rule, where, why it is necessary, what risk it carries and how that is controlled, and who approved it. A **deviation permit** is a pre-approved deviation for a recurring case. The tool holds suppressions in the code or in a baseline; the argument for each belongs in the deviation record.

## Hollow use

Suppression comments with no deviation record behind them. One permit stretched over cases it was not written for.

## Probes

None. Not installed here. Read the family file.
