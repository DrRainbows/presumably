# Nessus

From Tenable. The same scanner underlies Tenable's hosted and on-premises management products.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every address below is a lead.

## At a glance

- **Family:** 10, checking (security checking).
- **Memory for:** for every machine scanned, every known vulnerability and configuration weakness found on it, with the evidence, and when each was first and last seen.
- **Engine:** some two hundred thousand individual checks, each for one known flaw or setting, run against machines over the network or by logging in.
- **Speak to it:** an export file in XML, and web interfaces on the scanner and on the management products.
- **Unlike its family:** the most widely used vulnerability scanner. The United States Department of Defense's standard scanning system is built on it.

## Made because

Released in 1998 as a free scanner; its author founded a company around it in 2002. Every organization has more machines than it can inspect by hand and new flaws are published daily, so the comparison of "what is installed" with "what is known to be flawed" had to be automatic and repeated.

## What it holds

- **Plugin:** one check, with an id, the flaws it relates to, a severity and a suggested fix.
- **A finding:** a plugin that fired on a host and port, with the output that shows why.
- **Compliance results:** pass, fail or warning for each line of a configuration baseline.
- **In the management products, a state** for each finding on each machine: new, active, fixed, and **resurfaced** for one that was fixed and came back.
- **Accept-risk and recast rules:** a rule that hides or re-grades a finding, with a comment and an expiry date.

## The six things

A finding has its basis in the plugin output. Whether the scan logged in matters greatly: without credentials much is missed, and the result does not say what it could not see.

## Exits

Fixed (no longer detected); accepted, by a rule with an expiry; re-graded. "Resurfaced" names the fix that did not hold.

## Speak to it

The `.nessus` export: a `ReportHost` per machine with its properties, and under it a `ReportItem` per finding with port, severity, plugin id and name, and child elements for the flaw identifiers, the score, the output and the solution.

## Hollow use

- Scans without credentials reported as full assessments.
- Accept-risk rules renewed each time they expire.
- The monthly report sent and nobody assigned to its contents.

## Without it

The findings fit a plain record. What stays: the library of checks, kept current by someone, and a look at the real machines.

## Probes

None. Not installed here.
