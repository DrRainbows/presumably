# Mendix

Part of Siemens since 2018.

## Status

Recalled on 2026-11-26; known thinly. Not checked against the product.

## At a glance

- **Family:** 7, planning and tracking work (the skeleton sold bare).
- **Memory for:** applications described as models: a data model, visual logic, pages, workflows and access rules.
- **Engine:** it builds and runs an application from the model.
- **Speak to it:** each application exposes only the interfaces its builders published. The models themselves can be read and written by a programming kit.
- **Unlike its family:** it is Siemens' layer for building small, role-specific applications over its product data and factory systems. A shop-floor screen that shows a part's bill of materials and change status, without the full product data client, is the typical thing made with it.

## Made because

Founded in Rotterdam in 2005 so that business people and developers could build applications together from visual models. Siemens bought it to let customers put their own screens over Teamcenter and its other systems.

## What it holds

Entities with attributes and associations, and optional system members on each entity for owner, created date, changed date and changed by. Logic drawn as flows. Pages. Human workflows with user tasks. Access rules per entity and role.

## The six things

The skeleton's fields are tick boxes on each entity: the builder decides whether a record remembers who made and changed it.

## Patterns frozen in

A remedy for F11 (a person carries it between the tools): a small application that shows one role what it needs from several systems.

## Probes

None. Not exercised here.
