# Klocwork

From Perforce.

## Status

Recalled on 2026-11-26; known thinly. Not checked against the product.

## At a glance

- **Family:** 10, checking (static analysis).
- **Memory for:** as [Coverity](coverity.md): defects and rule violations found in source code, with their status over time, on a central server.
- **Engine:** analysis across files for C, C++, C#, Java and others, with checks against the embedded coding standards, and a quick analysis of just the changed files on a developer's own machine.
- **Speak to it:** command-line programs and a web interface on the server.
- **Unlike its family:** built for very large embedded code bases, and its list of statuses is unusually fine about time.

## Made because

It was spun out of a Canadian telephone equipment maker in 2001, where it had been written to analyse switch software of tens of millions of lines. Car, medical and telecom suppliers are its market.

## Exits

Its issue statuses: Analyze (not yet looked at), Fix, Fix in Next Release, Fix in Later Release, Defer, Filter, Ignore, Not a Problem. "Not a problem" is the report being wrong. "Ignore" is the difference accepted. Three of the eight are ways of putting off, each further than the last.

## Probes

None. Not installed here. Read the Coverity file and the family file.
