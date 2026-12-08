# Workfront

From Adobe.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every address below is a lead.

## At a glance

- **Family:** 7, planning and tracking work (trackers).
- **Memory for:** the work of large marketing and creative departments: requests coming in through queues, projects made from templates, tasks, reviews of files, time and capacity.
- **Engine:** routing of requests; staged review and approval of documents.
- **Speak to it:** a REST interface that names object types by short codes.
- **Unlike its family:** an assignee accepts. A task shows a "work on it" button, and pressing it records that the person has taken the work on. The assignee also reports a condition: going smoothly, some concerns, or major roadblocks.

## Made because

It began in Utah in 2001 as a general project tool and found its market in corporate marketing, where hundreds of requests a week arrive from the rest of the company and each piece of creative work must be reviewed by several people before release. Adobe bought it in 2020.

## What it holds

- **Request queues** with forms and routing rules. A request (stored as an "issue") can be converted to a task or a project.
- **Projects, tasks, assignments** to people or roles.
- **Approvals** on work and on documents, in stages, each reviewer giving a decision: approved, approved with changes, changes required, not relevant.
- **Custom forms,** whose fields carry a prefix in the interface.
- **Time sheets, capacity plans, portfolios.**

## The six things

Two things most trackers lack: a record that the assignee took the work on, and a typed self-report of how it is going.

## Speak to it

`https://<domain>.my.workfront.com/attask/api/<version>/task/search?projectID=<id>&fields=name,status,assignedToID,plannedCompletionDate`. Object codes include `PROJ`, `TASK`, `OPTASK` (a request or issue), `USER` and `ASSGN`.

## Patterns frozen in

F3 (a promise has a name and a date), with the promise actually made.

## Hollow use

"Work on it" pressed on everything on Monday morning. Condition left at "going smoothly".

## Without it

All of it.

## Probes

None. Not exercised here.
