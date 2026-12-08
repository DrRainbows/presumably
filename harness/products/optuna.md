# Optuna

Open source, from a Japanese company.

## Status

Checked in part on 2026-11-26: version 5.0.0 is installed in this machine's system Python (seen here). No study was run. That version is newer than the one the assistant remembers, so the rest, recalled the same day, may be out of date; read its documentation before relying on a detail.

## At a glance

- **Family:** 20, finding out (experiments in machine learning).
- **Memory for:** a "study": a search for the best settings of something, with every trial made, its settings, its result and its state.
- **Engine:** it proposes the next settings to try from the results so far, and can stop a trial early when it is clearly losing.
- **Speak to it:** a Python library and a small command line. A study can be kept in a database file so that it survives and can be shared.
- **Unlike its family:** the search is written as ordinary code. It is used well beyond machine learning, wherever something has knobs and a score.

## What it holds

A trial is running, complete, pruned (stopped early) or failed. Pruned and failed trials stay in the record with what they reached.

## Patterns frozen in

C9 (try it early where it is cheap), G5 (nothing erased) for the trials that lost.

## Probes

```probes
optuna --version => optuna
```
