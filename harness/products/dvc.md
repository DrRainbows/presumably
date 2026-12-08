# DVC

Data Version Control. Open source. Its ownership changed recently; check who keeps it now.

## Status

Recalled on 2026-11-26; known thinly. Not checked; it is not installed here. The commands below are leads.

## At a glance

- **Family:** 20, finding out (experiments in machine learning), and 6, product data and change.
- **Memory for:** versions of large data files and models, and the steps that turn one into another.
- **Engine:** the large file goes to a separate store. [Git](git.md) keeps a small pointer file with a fingerprint of the content. A pipeline file lists each step with what it reads and writes, and a lock file records the fingerprint of every input and output of the last run.
- **Speak to it:** `dvc status`, `dvc dag`, and `dvc repro`, which re-runs only the steps whose inputs changed.
- **Unlike its family:** it puts data under the same history as code, so a commit names exactly which data, which code and which result belong together.

## Patterns frozen in

G8 (point, do not copy), G4 (who said it, when, on what basis), G7 (computed, not stored).

## Probes

None. Not installed here.
