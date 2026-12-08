# Spinnaker

Open source, from Netflix.

## Status

Recalled on 2026-11-26; known thinly. Not checked against a system.

## At a glance

- **Family:** 8, making (the software factory).
- **Memory for:** delivery pipelines to several clouds, their runs, and what is deployed where.
- **Engine:** it deploys by a chosen strategy: all at once behind a switch, a little at a time, or a trial on a small share of the traffic.
- **Unlike its family:** it made two things ordinary. A stage called manual judgment stops for a person. And in a trial, the new version's measurements are compared with the old version's and scored, and the score decides whether to go on or go back.

## Exits

The scored trial is an acceptance rule written in advance: how much worse the new version may be and still pass.

## Things an agent gets wrong

It is heavy to run, and many teams have moved to [Argo CD](argo-cd.md). Ask whether it is still the path to production.

## Probes

None. Not installed here.
