# Fortify

From OpenText. Earlier owned by HP and Micro Focus.

## Status

Recalled on 2026-11-26; known thinly. Not checked against the product.

## At a glance

- **Family:** 10, checking (static analysis for security).
- **Memory for:** security weaknesses found in source code, held per application version on a central server, with an auditor's judgement on each.
- **Engine:** security-focused analysis of source in many languages, and a separate scanner for running web applications.
- **Speak to it:** a command-line analyser that writes a result file, the server's web interface, and a newer unified command line.
- **Unlike its family:** the long-standing choice of governments, defense contractors and banks. Scans are slow and findings many, so a dedicated auditor role grew up around it.

## Made because

Founded in California in 2003, when attacks on web applications made source code security a board matter. Rules for government systems came to require evidence of such analysis, and this was the tool the rules were written around.

## What it holds

- **Application > version > issues.**
- **Issue:** a category, a place in the code, and a priority of critical, high, medium or low worked out from impact and likelihood.
- **Audit:** on each issue an "analysis" value (not an issue, reliability issue, bad practice, suspicious, exploitable), comments and history.

## Exits

The analysis value is the triage. "Not an issue" is the report being wrong. "Exploitable" sends it to be fixed. Accepting a real weakness is done outside the tool, in the system's risk acceptance paperwork.

## Hollow use

Scans run to produce the file an authority asks for, with every finding marked "not an issue" by one auditor in one sitting.

## Probes

None. Not installed here. Read the family file.
