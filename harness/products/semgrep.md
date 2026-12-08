# Semgrep

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every command below is a lead.

## At a glance

- **Family:** 10, checking (static analysis). The core is open source; the cross-file analysis and the hosted platform are paid.
- **Memory for:** rules, each a pattern that looks like the code it should match, and the findings from running them.
- **Engine:** pattern matching that understands the structure of code in some thirty languages, with tracking of untrusted data in its fuller modes. It needs no build.
- **Speak to it:** the `semgrep` command line, with output as JSON or SARIF.
- **Unlike its family:** a rule can be written in minutes by the people who own the code. Teams turn their own past mistakes into rules.

## Made because

It descends from a pattern-matching tool written at Facebook and was released in 2020 by a security start-up. The heavy analysers took hours and could not be taught a company's own conventions. A rule that reads like a code snippet with blanks in it could be written by any engineer and run on every change in seconds. A licence change at the end of 2024 led to a community copy called Opengrep.

## What it holds

- **Rule** (YAML): an id, a message, a severity, languages, and a pattern such as `requests.get(..., verify=False)`. `$X` stands for any expression and `...` for anything. Patterns combine with either, not and inside.
- **A registry** of shared rule sets.
- **Findings:** rule id, file, lines and the matched code.
- **`# nosemgrep: <rule id>`** on a line suppresses that rule there.
- **On the hosted platform:** triage states of open, reviewing, fixed and ignored, the last with a reason of false positive, acceptable risk or no time.

## Speak to it

`semgrep scan --config auto --json` runs recommended rules. `--config <file or registry name>` chooses rules. `--baseline-commit <commit>` reports only findings that are new since that commit.

## Patterns frozen in

A11 (tell the others what broke) and D9 (let a machine make the check that recurs): a review comment made twice becomes a rule.

## Hollow use

- `nosemgrep` with no rule id and no reason.
- Rules written after an incident and switched off when they proved noisy.
- "No time" as the reason on most ignored findings.

## Without it

Rules and findings fit a plain record. A language model can apply a rule stated in words, though not with the same answer every time.

## Probes

None. Not installed here. It installs with `pip install semgrep`; the first probe would be `semgrep --version`.
