# STIG Viewer

A free program from the Defense Information Systems Agency, United States.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 12, risk, safety, reliability (security authorization), and 10, checking.
- **Memory for:** the department's configuration rules for a product (a "STIG": several hundred rules for one operating system or application), and for one machine, a checklist with the state of every rule.
- **Engine:** none of its own. It imports the results of an automatic scan and a person completes the rest.
- **Speak to it:** a desktop program. Checklists are files: `.ckl` (XML) in the older version and `.cklb` (JSON) in the newer.
- **Unlike its family:** the rules are public, and each one says how to check it and how to fix it.

## What it holds

Each rule has an identifier, a severity category (one is the most severe of three), the text of the check and of the fix. In a checklist each rule has a status: open, not a finding, not applicable, or not reviewed; with the details of the finding and a comment.

## The six things

"Not reviewed" is its own status. Nobody has looked, and the record says so. G9 (unknown is a value).

## Things an agent gets wrong

Counting "not reviewed" as passing. And a checklist for one machine says nothing about the next.

## Hollow use

"Not applicable" with no reason given. Hundreds of open findings carried from scan to scan.

## Probes

None. Not installed here.
