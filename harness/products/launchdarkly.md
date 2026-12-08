# LaunchDarkly

## Status

Recalled on 2026-11-26; known in outline. Not checked against an account. Every address below is a lead.

## At a glance

- **Family:** 8, making (the software factory), and 20, finding out.
- **Memory for:** every switch in a running product: what it controls, who is served which variation, who looks after it, every change to it, and whether it is still being read.
- **Engine:** rules evaluated inside the product for each user or request; release to a growing percentage; experiments; and going back automatically when a measure gets worse.
- **Speak to it:** a REST interface and a command line tool.
- **Unlike its family:** it separates putting code into production from turning it on for people. That makes a release a step that can be undone in seconds.

## What it holds

- **Flags,** each with variations, targeting rules per environment, a maintainer and tags.
- **An audit log:** every change with who, when and an optional comment. Changes in production can require approval.
- **A status for each flag:** new, active, launched (serving one value to everyone), or inactive (not read lately).
- **References in code:** where each flag is read in the source, so that it can be removed.

## Speak to it

- `https://app.launchdarkly.com/api/v2/flags/<project>` lists flags; `/api/v2/auditlog` lists changes. A token goes in the `Authorization` header.

Things an agent gets wrong: turning a flag is a change to production. Ask first.

## Hollow use

Hundreds of flags meant to be temporary and never removed. Nobody knows what turning one off would now do. The tool lists them; whether anyone acts on the list is the practice.

## Patterns frozen in

C9 (try it early where it is cheap), C7 (a gate before each step you cannot undo) answered by making the step undoable. E3 (the standing mismatch), as the list of stale flags.

## Probes

None. It is a hosted service.
