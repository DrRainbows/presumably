# Inspect

From the United Kingdom's AI Security Institute.

## Status

Recalled on 2026-11-26; known thinly. Not checked against the product. This is a fast-moving area and the assistant's knowledge of it is less reliable than usual; read the tool's own documentation before relying on any detail.

## At a glance

- **Family:** 10, checking (checking assistants and models). Open source.
- **Memory for:** evaluations of language models, and a log of each run that keeps every sample's whole exchange with the model and its score.
- **Engine:** running a set of samples through a model under a chosen method, including with tools in a sandbox, and scoring the answers.
- **Speak to it:** a Python package and its command line, with a viewer for logs.
- **Unlike its family:** it comes from a government body that tests models before release, and it keeps the full transcript behind every score.

## Made because

Released in 2024. The institute needed evaluations that others could rerun and inspect, and the field had only one-off scripts whose results could not be compared or checked.

## What it holds

- **A task:** a set of samples (an input and a target), a solver that says how the model is driven, and a scorer.
- **A log** per run: the model, the settings, the versions of the code, and for each sample the messages, any tool calls, the score and any error.

## The six things

For a score, basis in full: the transcript of each sample, and the exact code and model that produced it. That is what makes one laboratory's number checkable by another.

## Hollow use

A headline score quoted without the log; samples that errored counted as failures, or silently dropped.

## Probes

None. Not installed here.
