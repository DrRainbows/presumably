# YouTrack

From JetBrains.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every address below is a lead.

## At a glance

- **Family:** 7, planning and tracking work (trackers).
- **Memory for:** issues with fields set per project, boards, time logged, a knowledge base, and help-desk tickets.
- **Engine:** workflows written as code: rules that run on a change or on a schedule, including state machines.
- **Speak to it:** a REST interface that returns only the fields named in the request; and, for people, a query language and a command language typed into one box.
- **Unlike its family:** everything is done by typing. A search reads like a sentence (`project: X #Unresolved Assignee: me`) and so does an edit (`state In Progress assignee me`). It can be run on a company's own servers.

## Made because

A maker of programming editors built the tracker its own developers wanted in 2009: driven from the keyboard, with rules they could write themselves.

## What it holds

Issues with an id of a project key and a number, custom fields, links of customizable types, comments and attachments whose visibility can be limited to a group, work items for time, and a history of changes.

## The six things

Rules in code can enforce what other trackers leave to habit: require a due date for a critical issue, or raise the priority of one that has waited too long. That second kind is a clock on a standing item, written down.

## Speak to it

`GET https://<instance>/api/issues?query=<search>&fields=idReadable,summary,customFields(name,value(name))`, with a bearer token. `issues/<id>/activities` gives the history.

## Probes

None. Not installed here.
