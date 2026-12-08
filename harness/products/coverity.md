# Coverity

Now from Black Duck Software, the former software security division of Synopsys.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Command names below are leads.

## At a glance

- **Family:** 10, checking (static analysis).
- **Memory for:** defects found in source code without running it, each with the path through the code that leads to it, and the triage of each over time.
- **Engine:** analysis that follows values across functions and files to find leaks, null uses, races and injection paths, with a low rate of false alarms for its depth.
- **Speak to it:** command-line programs that watch a real build, analyse, and send results to a server; the server's web interface.
- **Unlike its family:** a defect keeps its identity from one analysis to the next, even as the code around it moves, so its triage is done once and remembered.

## Made because

It came out of a Stanford research group in 2002, which had shown that a compiler-like tool could find thousands of real bugs in the Linux kernel. The founders' lesson from selling it was that accuracy mattered more than finding everything: developers stop reading after a few false alarms. A free service has scanned major open-source projects since 2006.

## What it holds

- **Stream:** the successive analyses of one code base. **Snapshot:** one analysis.
- **Defect:** an id that persists, a checker name (such as `RESOURCE_LEAK` or `NULL_RETURNS`), a file and function, and **events:** the numbered steps through the code that lead to the fault.
- **Triage** on each defect: a classification (unclassified, pending, false positive, intentional, bug), a severity, an action (undecided, fix required, fix submitted, modeling required, ignore), an owner and comments, with history.
- **Components:** areas of the code with owners.

## The six things

A defect is a claim with its basis attached (the event path). Triage records who decided what it was and when.

## Exits

The classifications are the exits: bug (it gets fixed), false positive (the report was wrong), intentional (the difference is accepted). "Modeling required" is a fourth kind: the tool's picture of the code is wrong and should be corrected, so the report will be right next time.

## Speak to it

`cov-build --dir <folder> <build command>` captures the build. `cov-analyze --dir <folder>` analyses. `cov-commit-defects` sends to the server. `cov-format-errors --dir <folder> --json-output-v7 <file>` writes findings as JSON without a server.

## Hollow use

- Thousands of defects left unclassified for years.
- "Intentional" applied by pattern to a whole checker.
- New defects never looked at because the count was already large.

## Without it

Findings and triage fit a plain record. The analysis is computation; language models now do a rougher version of it by reading.

## Probes

None. Not installed here.
