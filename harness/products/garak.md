# garak

Maintained at NVIDIA.

## Status

Recalled on 2026-11-26; known thinly. Not checked against the product. This is a fast-moving area and the assistant's knowledge of it is less reliable than usual.

## At a glance

- **Family:** 10, checking (checking assistants and models). Open source.
- **Memory for:** a report of which known kinds of attack or misuse a language model gave way to.
- **Engine:** a library of probes, each a set of attempts to make a model misbehave, and detectors that judge each response.
- **Speak to it:** a Python command line. Results are written as a file with one line per attempt, and a summary page.
- **Unlike its family:** a scanner in the manner of the network vulnerability scanners: point it at a model and get a list of weaknesses by category.

## Made because

Started in 2023 by a researcher in language technology. Each new weakness of language models was being demonstrated once in a paper and then forgotten. Collecting them as runnable probes made a standing check that any model could be put through.

## What it holds

Probes grouped by kind of failure; for each attempt, the prompt sent, the outputs received and each detector's verdict; a pass rate per probe; and a separate file of the attempts that succeeded.

## The six things

A pass rate depends on the probes' version and the detectors used. A model that "passes" has resisted these attempts, on this day.

## Probes

None. Not installed here.
