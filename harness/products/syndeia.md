# Syndeia

From Intercax.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 18, integration and data (between engineering tools), and 4, architecture and system models.
- **Memory for:** links between items that live in different engineering tools: a block in a system model and a part in the product data system, a requirement and a test, a parameter and a simulation.
- **Engine:** it compares the two ends of a link and shows whether they still agree; it can copy values across in either direction, or build a structure in one tool from a structure in the other.
- **Speak to it:** plugins inside the modelling tools, and a server with a REST interface that holds the links as a graph.
- **Unlike its family:** it came from a university group in Georgia and is built around the system model. It keeps the link and leaves the items where they are.

## What it holds

Links of several kinds: a plain reference; a data map, in which named attributes on both ends are compared; a transformation, in which one side's structure was generated from the other's. Each link knows when the two ends were last compared and what differed.

## The six things

What it answers is its whole content. Who made a link and when are kept. Why two things are linked is not.

## Hollow use

Thousands of links generated in one run to show coverage, and never compared again.

## Patterns frozen in

G8 (point, do not copy), F8 (line of sight to the want).

## Probes

None. Not installed here.
