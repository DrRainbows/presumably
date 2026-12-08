# The FAR and DFARS

The Federal Acquisition Regulation of the United States, and the defense department's supplement to it.

## Status

Checked in part on 2026-11-26: the government's electronic code of regulations lists Title 48, "Federal Acquisition Regulations System", last amended on 2026-11-19 (seen here). The text itself was not read on this date. The rest was recalled and is known in outline.

## At a glance

- **Family:** 19, rules and records between organizations (government buying).
- **Memory for:** the rules by which the federal government buys, and the standard clauses that go into its contracts.
- **Speak to it:** it is public text, at the government's acquisition site and in the electronic code of regulations, which has an open interface (seen here).
- **Unlike its family:** it is the rule and not a register. It reaches every level of a supply chain, because a prime contractor must pass many of its clauses down to its suppliers.

## What it holds

Parts by subject, and in one part the clauses themselves, each with a number and a date. A contract lists the clauses that apply, by number and date, and so brings their text in by reference.

## Things an agent gets wrong

- **Reading the current text for an old contract.** A contract is bound by the clause as dated in it.
- **Reading the old text for a new contract.** The regulation has been under wholesale rewriting since 2025, with agencies issuing their own departures in the meantime. Check the current text and the agency's.
- **Deciding what a clause requires.** That is for the contracts manager and counsel.

## Patterns frozen in

A7 (a rule from outside), C2 (a promise makes asks one level down), G8 (point, do not copy).

## Probes

```probes
curl -s -A harness-check/1.0 https://www.ecfr.gov/api/versioner/v1/titles.json => Federal Acquisition Regulations System
```
