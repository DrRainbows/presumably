# Palantir Foundry

## Status

Recalled on 2026-11-26; known in outline. Not checked against a system.

## At a glance

- **Family:** 13, operating and sustaining (health monitoring), and 18, integration and data.
- **Memory for:** copies of the data of an organization's other systems, joined; and above them a model of the organization in its own terms: objects such as an aircraft, a work order, a part or a supplier, the links between them, and the actions a person may take on them.
- **Engine:** pipelines that transform data; the model of objects; applications built on it; and, since 2023, AI agents that read and act through the same model.
- **Speak to it:** interfaces for its datasets and its objects; code in its own workspaces.
- **Unlike its family:** it is not a monitoring product. It is a layer placed over all of an organization's tools, and maintenance of fleets is one of its best-known uses. An aircraft maker runs its data service for airlines on it.

## What it holds

- **Datasets,** each knowing exactly which inputs and which version of which code produced it. Changes are made on branches and merged, as with source code.
- **The ontology:** object types, link types and action types. An action is a defined change (reschedule this work order) with rules for who may take it, and each use is logged and can be written back to the source system.
- **Permissions** that follow the data: a restriction on an input applies to everything derived from it.

## The six things

| Thing | In Foundry |
|---|---|
| Kind | Not fixed; the customer's object types decide. |
| Who, and with what authority | The user of each action, checked against that action's rules. |
| When | Kept on every dataset version and every action. |
| Basis | Strong for data: the full line of descent of every number. |
| What it answers | Links between objects, as the customer defines them. |
| Who may read | Markings on data, inherited along the line of descent. |

## Same thing elsewhere

Everything in it is a copy of something elsewhere, refreshed on a schedule. Ask how old a figure is.

## Without it

It is the nearest commercial thing to a common layer over all tools: items with links, history and permissions, and defined acts upon them. What the customer must still supply is the content model, and what it does not supply is the kinds of statement.

## Patterns frozen in

G4 (who said it, when, on what basis), for data. G7 (computed, not stored). G14 (fix the envelope, leave the content).

## Probes

None. Not installed here.
