# Graphiti

Open source, from Zep.

## Status

Recalled on 2026-11-26; known thinly. Not checked against the software.

## At a glance

- **Family:** 18, integration and data (stores for an assistant's memory and lookup).
- **Memory for:** what an assistant has learned from conversations and documents, as a graph of facts, each with the time it held true.
- **Engine:** a language model reads each new piece ("episode"), draws out the things and the facts in it, and joins them to the graph. Search combines similarity, words and the graph's links.
- **Speak to it:** a Python library over a graph database; it can be offered to assistants through the [Model Context Protocol](model-context-protocol.md).
- **Unlike its family:** it keeps two times for every fact: when it was true in the world, and when the assistant learned it. A new fact that contradicts an old one does not replace it. The old fact is given an end date and stays.

## The six things

Each fact points back to the episode it was drawn from. Among the stores for assistants, that is the nearest to "who said it, when, on what basis".

## Things an agent gets wrong

The facts were extracted by a model. Each is a reading of its source, and the source is the authority.

## Patterns frozen in

G5 (nothing erased), C6 (which definition, which unit, as of when), G4 (who said it, when, on what basis).

## Probes

None. Not installed here.
