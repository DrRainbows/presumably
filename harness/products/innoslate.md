# Innoslate

From SPEC Innovations.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 3, needs and requirements, and equally 4, architecture and system models.
- **Memory for:** requirements and a system model in one database of typed entities: actions, assets, requirements, risks, decisions, costs, times and the relations among them.
- **Engine:** simulation of the behaviour diagrams, stepping through actions with durations, resources and chance, including repeated runs with random draws. A checker of requirement wording.
- **Speak to it:** a browser. It has an interface for programs and imports and exports of several kinds; details not known.
- **Unlike its family:** the requirement and the model element are rows in the same store, so tracing a requirement to a function is a relation, not a link between two tools. Its language (LML) is deliberately small.

## Made because

SPEC Innovations, a small systems engineering firm in northern Virginia led by Steven Dam, built it from about 2012 for United States defense and federal work. The aim was one browser tool for a whole systems engineering effort, simple enough for people who would never learn SysML, and able to run on government networks, including closed ones. The Lifecycle Modeling Language behind it came from the same circle.

## What it holds

- **Entities** of the classes in LML: Action, Asset, Requirement, Statement, Artifact, Characteristic, Risk, Decision, Cost, Time, Measure, Location, Input/Output, Conduit and others, each with a number, name, description and attributes.
- **Relations** in named pairs: decomposed by / decomposes, performed by / performs, traced to / traced from, satisfied by / satisfies, verified by / verifies.
- **Diagrams** drawn from the same entities: action diagrams, asset diagrams, and SysML and DoDAF views.
- **Documents:** a requirements document is an ordered view of Statement and Requirement entities.
- Test cases and results; baselines; comments and reviews.

**Ask the tool what it holds:** its schema editor lists the classes, attributes and relations, including any the installation added.

## The six things

As the family for requirements. Because the model is in the same store, "what it answers" reaches further: a requirement can be traced to the action or asset that meets it and to the test that checks it without leaving the tool.

## Engine

The simulator is a real engine. It runs an action diagram as a process: each action takes time and resources, branches have probabilities, and the result is a timeline with cost and resource use. A plain record of the same actions would not give that.

## Hollow use

As the family, and: action diagrams drawn for a review and never simulated; a wording score treated as approval.

## Without it

The records fit a plain record. The simulation would have to be computed some other way.

## Probes

None. Not installed here.
