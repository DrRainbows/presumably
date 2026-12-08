# Azure DevOps Boards

The work tracking part of Microsoft's Azure DevOps, which also holds code ([Azure Repos](azure-repos.md)), build pipelines and tests ([Azure Test Plans](azure-test-plans.md)).

## Status

Recalled on 2026-11-26; known well. Not checked against the product. Every address below is a lead.

## At a glance

- **Family:** 7, planning and tracking work (trackers).
- **Memory for:** work items of several types, their links to each other and to code, builds and tests, and every revision of each.
- **Engine:** a query language over work items, including queries about the past.
- **Speak to it:** a REST interface, an OData interface for analysis, and the `az boards` commands.
- **Unlike its family:** a state change carries a reason, links have types and directions, and a query can ask what the items looked like on a past date. Regulated companies keep requirements, tests, code and builds here under one audit trail.

## Made because

It descends from Microsoft's own development server of 2005. Its design reflects large teams that wanted traceability from a requirement through code to a test and a release, with nothing leaving the one system.

## What it holds

- **Organization > project > teams.** An **area path** says whose the work is; an **iteration path** says when.
- **Work item types,** set by the project's process. One process has epic, feature, user story, task and bug. Another, made for formal development, adds requirement, change request, risk, review and issue.
- **State** and **reason.** Each move to a new state records why: fixed, as designed, cannot reproduce, deferred, duplicate, obsolete, and others.
- **Links** with a type and direction: parent and child, predecessor and successor, duplicate, tested by, affects, and links to commits, pull requests and builds.
- **Revisions:** every change to every field.
- **Boards** with limits on work in progress, backlogs, sprints and delivery plans.

**Ask the tool what it holds:** list the project's work item types, and for one type its fields and states.

## The six things

Better than most trackers on two. "What it answers" is a typed link, including from a test to the requirement it tests. And the reason on each state change is a small record of which exit was taken.

## Exits

The reasons are the exits: fixed; as designed (the report was wrong, or the ask stands as is); cannot reproduce; deferred; duplicate; won't fix; obsolete.

## Speak to it

| To do this | Call |
|---|---|
| One item with its links | `GET https://dev.azure.com/<org>/<project>/_apis/wit/workitems/<id>?$expand=relations&api-version=7.1` |
| Its history | `GET .../_apis/wit/workitems/<id>/updates` |
| A query | `POST .../_apis/wit/wiql` with a query in the body |

The query language: `SELECT [System.Id] FROM WorkItems WHERE [System.State] <> 'Closed' ORDER BY [System.ChangedDate] DESC`. Adding `ASOF '2026-01-01'` asks for the items as they were on that date.

## Patterns frozen in

C6 (which definition, as of when), in the query language. C3 (every ask says how it will be answered), as the link from requirement to test.

## Hollow use

As the family's tracker signs. Particular to this tool: the reason left at its default on every state change.

## Without it

All of it.

## Probes

None. Not installed here.
