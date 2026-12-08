# Zephyr (test management)

From SmartBear. Three products: Zephyr Scale, Zephyr Squad and Zephyr Enterprise. The real-time operating system also called Zephyr is a different thing.

## Status

Recalled on 2026-11-26; known thinly. Not checked against the product.

## At a glance

- **Family:** 10, checking (test management).
- **Memory for:** test cases, test cycles and executions, kept inside Jira (Scale and Squad) or beside it (Enterprise).
- **Engine:** reports of coverage and progress.
- **Speak to it:** a web interface per product. For Scale in the cloud it lives at the vendor's own address, not Jira's.
- **Unlike its family:** the other large test add-on for Jira, alongside [Xray](xray.md). Scale keeps test cases as its own records with versions and folders, where Xray makes them Jira issues.

## Made because

The same force as Xray. The three products came from separate acquisitions, which is why a company may say "we use Zephyr" and mean any of three data models.

## What it holds

Test cases with steps and versions; cycles that group executions for a release; executions with a status of pass, fail, blocked, in progress or not executed; links to Jira issues as the things covered and as defects.

## Things an agent gets wrong

Assuming which Zephyr. Ask, or look at which add-on is installed, before calling anything.

## Probes

None. Not installed here. Read the Xray file and the family file.
