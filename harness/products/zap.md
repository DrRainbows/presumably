# ZAP

The Zed Attack Proxy. Long an OWASP project; its core team has worked at Checkmarx since 2024.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every command below is a lead.

## At a glance

- **Family:** 10, checking (security checking). Open source.
- **Memory for:** alerts about weaknesses in a web application, found by watching and probing it while it runs.
- **Engine:** a crawler, a passive scanner that only observes traffic, and an active scanner that sends attacks.
- **Speak to it:** packaged scans run from a container, an automation file in YAML, a local web interface for programs, and reports in JSON, XML, SARIF, HTML or Markdown.
- **Unlike its family:** the free counterpart of [Burp Suite](burp-suite.md), and the scanner most often run automatically in build pipelines.

## Made because

Started in 2010 so that developers and testers, not only specialists, had a free tool to check a web application. Its maintainers put most of their effort into making it run unattended.

## What it holds

- **Alert:** a name, a risk (high, medium, low, informational), a confidence (high, medium, low, or marked by a person as false positive or confirmed), the address and the evidence.
- **Context and scope:** which addresses belong to the application under test.
- **A rules file** for automated runs, setting each rule to ignore, warn or fail.

## Exits

In the rules file, "ignore" is the accepted difference and "fail" makes a rule a gate. A person marking an alert as false positive is the report being wrong.

## Speak to it

The baseline scan crawls briefly and scans passively: `zap-baseline.py -t <address> -J <report.json>` in its container. The full scan attacks. Run either only against an application whose owner has agreed, and the full scan never against production without that agreement in writing.

## Hollow use

A baseline scan in the pipeline with every rule set to warn, so the build is always green.

## Without it

As Burp Suite.

## Probes

None. Not installed here. It runs in a container without an account.
