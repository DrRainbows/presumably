# SiliconExpert

Owned by [Arrow](arrow.md).

## Status

Recalled on 2026-11-26; known thinly. Not checked against an account.

## At a glance

- **Family:** 9, supply chain (supplier risk and part data), and 5, detailed design and analysis.
- **Memory for:** the facts about electronic components that are not on the data sheet: each part's stage of life and a forecast of its years remaining, makers' notices of change, compliance with substance rules, equivalent parts from other makers, reports of counterfeits, and where it is made.
- **Engine:** it takes a bill of materials and returns the risk of each line.
- **Speak to it:** its website and a web interface for programs.
- **Unlike its family:** a database of several hundred million parts that design and buying teams subscribe to.

## Things an agent gets wrong

Its forecast of a part's remaining years is an estimate by the vendor, not a statement by the part's maker. The maker's own notice is the fact.

## Patterns frozen in

C12 (risk is a report about the future), C15 (everything is a version of something older), as a part's line of successors.

## Probes

None. It is a hosted service.
