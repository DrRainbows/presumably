# PTC Codebeamer

Earlier written codeBeamer ALM, from Intland Software.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every address below is a lead: try it read-only first.

## At a glance

- **Family:** 3, needs and requirements. Also holds risks, tests, defects and releases.
- **Memory for:** items in trackers, where a tracker is a typed list with its own fields and workflow.
- **Engine:** workflow with guards and actions on each move; suspect flags; baselines of a whole project.
- **Speak to it:** a web interface returning JSON, with a query language close to SQL.
- **Unlike its family:** everything is a tracker. A requirements specification is a tracker shown as a document. It ships with ready-made project templates for the car and medical safety standards.

## Made because

Intland Software, based in Stuttgart, started with a collaboration tool for software developers and turned it into lifecycle management for German car suppliers working to ISO 26262 and Automotive SPICE, and for medical device makers. PTC bought the company in 2022 to cover software and requirements beside its Windchill product data system.

## What it holds

- **Project > trackers > items.** Each tracker has a type (requirement, risk, test case, bug, task, change request and others), its own fields and its own workflow. Items have a number unique across the server.
- **References and associations** between items, with suspect flags. Fields can be reference fields that point at items in another tracker.
- **Document view:** the tree of items in a tracker, read as a document.
- **Baselines** of a project. **Branches** of trackers for product variants.
- **Reviews** with votes and signatures. **Test sets and runs.** **Releases.**

**Ask the tool what it holds:** list a project's trackers, then read each tracker's fields and its workflow through the interface. The installation serves a page describing every call.

## Exits

Per tracker, through its workflow. The templates for the safety standards come with states and required reviews already set, so an installation's exits often mirror a standard's wording more than the team's practice.

## Speak to it

Version 3 of the interface (recalled):

| To do this | Call |
|---|---|
| Projects | `GET /api/v3/projects` |
| Trackers of a project | `GET /api/v3/projects/<id>/trackers` |
| Fields of a tracker | `GET /api/v3/trackers/<id>/fields` |
| Items of a tracker | `GET /api/v3/trackers/<id>/items` |
| Query | `GET /api/v3/items/query?queryString=<cbQL>` |
| Relations of an item | `GET /api/v3/items/<id>/relations` |

The query language, cbQL, reads like SQL conditions: `tracker.id IN (1234) AND status = 'Accepted'`.

## Hollow use

As the family, and: a template's full set of trackers present in every project, most of them empty; workflow states passed through in seconds to reach the one that unlocks editing.

## Without it

As the family.

## Probes

None. Not installed here. First reads on a real one: `GET /api/v3/projects`, then the trackers of one project.
