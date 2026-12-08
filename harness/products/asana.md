# Asana

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every address below is a lead.

## At a glance

- **Family:** 7, planning and tracking work (trackers).
- **Memory for:** tasks in projects, for teams outside engineering: marketing, operations, programme offices.
- **Engine:** none on the content. Rules that act on changes.
- **Speak to it:** a REST interface that returns few fields unless asked for them by name.
- **Unlike its family:** a task has exactly one assignee, by design. One task can sit in several projects at once. Goals can be linked to the projects that serve them.

## Made because

Founded in 2008 by a co-founder of Facebook and a colleague, who had built an internal tool to cut down on status meetings. Its premise is that every piece of work should have one name and one date on it, visible to everyone.

## What it holds

- **Task:** one assignee, a due date, a description, subtasks, followers, custom fields, and dependencies.
- **Project:** a list, board, timeline or calendar of tasks, in sections.
- **Approval:** a kind of task whose outcomes are approved, changes requested or rejected.
- **Status update** on a project or portfolio: on track, at risk or off track, with text, an author and a date.
- **Goals,** linked to projects and portfolios.
- **Stories:** the log of everything that happened to a task, with who and when.
- **My Tasks:** each person's private ordering of what is assigned to them.

## The six things

One who answers, on every task. Completion is a tick by the assignee, and the person who asked has no step of their own unless the task is an approval. A goal link is line of sight to the want (pattern F8).

## Speak to it

Base `https://app.asana.com/api/1.0/`. `tasks?project=<id>&opt_fields=name,assignee.name,due_on,completed`; `tasks/<id>/stories` for history; status updates and goals under their own paths.

## Hollow use

As the family's tracker signs, and: tasks ticked complete by the assignee that the requester would not have accepted; goals linked to projects once and never reviewed.

## Without it

All of it.

## Probes

None. Not exercised here.
