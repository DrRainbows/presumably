# Tosca

From Tricentis.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 10, checking (test management and automation).
- **Memory for:** a model of an application's screens and interfaces, test cases assembled from that model without code, the test data they run over, and requirements weighted by business risk.
- **Engine:** driving business applications through their screens and interfaces; generating combinations of test data; working out how much of the weighted risk the executed tests cover.
- **Speak to it:** a Windows client on a shared repository, a server interface, and command-line runners for pipelines.
- **Unlike its family:** made for testers who do not program, and for packaged business software, SAP above all. It reports coverage of risk, not coverage of code or of requirements counted equally.

## Made because

Founded in Vienna in 2007. A bank or an insurer runs hundreds of packaged applications it did not write and must retest whenever any of them is patched. Its testers are business analysts. A tool that scans an application's screens into reusable parts, and lets tests be assembled from them, suited that work, and the SAP market adopted it as the standard for retesting after changes.

## What it holds

- **Modules:** the technical description of each screen or interface, scanned from the application.
- **Test cases** built from modules and values. **Test sheets** of data, with combination rules.
- **Requirements** with a weight from how often a function is used and how much damage its failure would do.
- **Execution lists and logs.**
- **A workspace** shared through check-out and check-in.

## The six things

It adds a number the others lack: how much each ask matters. Risk coverage is the weighted share of requirements with passing tests.

## Patterns frozen in

C10 (rigor in proportion to consequence), turned into a metric that orders the tests.

## Hollow use

Weights left at their defaults, so risk coverage is ordinary coverage under a grander name. Modules rescanned after each change with nobody reviewing what the tests now check.

## Without it

The records fit a plain record. Driving an application through its screens needs something that can.

## Probes

None. Not installed here.
