# OSF

The Open Science Framework, from a non-profit centre.

## Status

Checked in part on 2026-11-26: its public interface returned registrations without an account (seen here). The rest was recalled the same day and is known thinly.

## At a glance

- **Family:** 20, finding out (records of science).
- **Memory for:** research projects with their files and contributors; and registrations.
- **Speak to it:** an open interface at `https://api.osf.io/v2/` (seen here).
- **Unlike its family:** free and discipline-neutral, built in 2013 in answer to results that could not be repeated.

## The six things

A registration is a copy of a study's plan, frozen with a date. It cannot be edited or deleted. It can be kept private for a limited time and then becomes public, and if withdrawn it leaves a notice. A researcher states what they will do and how they will judge it before the data exists, and a third party holds the statement.

## With this theory

It is a promise placed in front of a report, so that the report can be checked against it.

## Patterns frozen in

C3 (every ask says how it will be answered), C5 (freeze it, then change it on purpose), G5 (nothing erased).

## Probes

```probes
curl -s -A harness-check/1.0 https://api.osf.io/v2/registrations/?page%5Bsize%5D=1 => "data"
```
