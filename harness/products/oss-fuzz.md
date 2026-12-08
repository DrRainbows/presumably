# OSS-Fuzz

A free service run by Google for open-source projects.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the service.

## At a glance

- **Family:** 10, checking (finding inputs that break it).
- **Memory for:** for each of over a thousand open-source projects: its fuzz targets, the bugs the service has found, the input that reproduces each, the range of changes in which each bug first appeared, and whether each is fixed.
- **Engine:** continuous fuzzing on a large fleet of machines, with automatic filing of bugs, automatic narrowing-down of when each was introduced, and automatic confirmation of fixes.
- **Speak to it:** a project joins by adding a few files to the service's public repository. Bugs appear in its tracker.
- **Unlike its family:** the whole loop runs by machine, between an organization and volunteers who owe it nothing, with a clock on every finding.

## Made because

Started in 2016, after a flaw in a widely used encryption library showed that software the whole internet depends on was maintained by a handful of unpaid people with no means to test it at scale. Google offered its fuzzing infrastructure to such projects for nothing.

## What it holds

- **A project's integration:** how to build it and which fuzz targets to run.
- **A bug report,** filed automatically: the kind of fault, the stack trace, a downloadable input that reproduces it, and the range of commits in which it first appears.
- **A disclosure deadline:** a report becomes public 90 days after it is filed, or 30 days after it is fixed.
- **Verification:** the service retries the input on each new build and closes the report when it no longer fails.

## The six things

Each report carries its basis (the input) and what it answers (the commit range). The reporter is a machine. The deadline is set by published policy.

## Exits

Fixed, confirmed by the machine; closed by the maintainers as not a real problem; or made public unfixed when the clock runs out. A standing mismatch is not allowed to stand quietly.

## Patterns frozen in

B7 (a loop between strangers), F6 (nested clocks), E1 (the loop) run end to end by a machine.

## Hollow use

A project that joined, whose fuzz targets reach almost none of its code, listed as "continuously fuzzed".

## Without it

The records fit a plain record. What stays: the machines, and a clock that someone outside the project enforces.

## Probes

None. It is a service.
