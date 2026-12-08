# GENESYS

From Vitech, now Zuken Vitech. Its predecessor was CORE.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 4, architecture and system models, and 3, needs and requirements.
- **Memory for:** a whole systems engineering effort as a database of typed entities and named relations: requirements, functions, components, interfaces, links, items, verification requirements, risks, issues.
- **Engine:** a simulator that runs the functional flow diagrams as a process with timing and resources.
- **Speak to it:** a Windows client on a database server, with a programming interface and scripts for reports. Details not known.
- **Unlike its family:** the database comes first and diagrams are views generated from it, including SysML views. Its own diagram, the enhanced functional flow block diagram, is older than SysML and still its best.

## Made because

Vitech, founded in Virginia in 1992, built CORE for United States defense and energy programs on the idea that systems engineering is a set of entities and relations, and that a tool should hold those and let any picture be drawn from them. GENESYS is its rewrite. Zuken, a Japanese maker of electrical design software, bought Vitech in 2019. Many systems engineering courses were taught on these tools.

## What it holds

- **Classes** such as Requirement, Function, Component, Interface, Link, Item, VerificationRequirement, Risk, Issue, each with a number, name, description and attributes.
- **Relations in named pairs,** many with attributes of their own: a function is `allocated to` a component, which `performs` it; a requirement is `basis of` a function; `decomposed by`, `traced from`, `verified by`.
- **Layers:** the method (STRATA) works requirements, behaviour and structure together one layer of detail at a time.
- **Issue and Risk** entities linked to what they concern. An issue has a decision and a status.

## The six things

Better than most of the family on one point: an open question is an entity (`Issue`) tied to the element it concerns, with alternatives and a decision, so a mismatch that is staying open has a record. Who decided is an attribute someone must fill.

## Engine

The simulator executes the functional flow: branches, loops, concurrency, durations, resource use. It finds logic that cannot complete and gives timelines.

## Hollow use

As the family, and: issues opened and never decided; functional flows drawn and never executed.

## Without it

The records fit a plain record; its entity-and-relation schema is close to one already. The simulation must be computed some other way.

## Probes

None. Not installed here.
