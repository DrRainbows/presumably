# Zenodo

Run by the European laboratory for particle physics.

## Status

Checked in part on 2026-11-26: its public interface answered a search without an account (seen here). The rest was recalled the same day and is known thinly.

## At a glance

- **Family:** 20, finding out (records of science), and 6, product data and change.
- **Memory for:** research outputs of any kind (data, software, reports, posters), each with a permanent identifier.
- **Speak to it:** an open interface at `https://zenodo.org/api/records` (seen here).
- **Unlike its family:** free, open to any field, and kept by an institution expected to outlast most companies.

## The six things

A deposit gets two identifiers: one for the work through all its versions, and one for each version. The first always leads to the latest; the second always to that exact state. A release of software on [GitHub](github.md) can be archived here automatically, which gives code something citable.

## Patterns frozen in

G3 (a name that does not change), twice over. G5 (nothing erased).

## Probes

```probes
curl -s -A harness-check/1.0 https://zenodo.org/api/records?q=systems+engineering&size=1 => "hits"
```
