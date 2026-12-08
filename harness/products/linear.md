# Linear

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. The query below is a lead.

## At a glance

- **Family:** 7, planning and tracking work (trackers).
- **Memory for:** issues by team, projects with written updates, and the requests from customers that led to them.
- **Engine:** none on the content. It is fast, and it automates the housekeeping: time boxes roll over, stale issues close.
- **Speak to it:** a GraphQL interface, and a connection for assistants.
- **Unlike its family:** it has opinions. New issues land in a triage queue where a person must accept, decline, merge or postpone each one. And an issue can be assigned to a person while delegated to a software agent: the person remains answerable.

## Made because

Founded in 2019 by designers and engineers who found the incumbent tracker slow and shapeless. Young software companies adopted it for its speed and for the working method that comes built in.

## What it holds

- **Issue:** an id made of a team key and a number, a status in one of six fixed categories (triage, backlog, unstarted, started, completed, cancelled), a priority, an estimate, an assignee, labels, relations (blocks, blocked by, duplicate, related) and sub-issues.
- **Triage:** the queue of incoming issues awaiting a decision.
- **Cycle:** a time box that starts and ends by itself and carries unfinished work forward.
- **Project:** a lead, milestones, and **updates:** dated posts by a named person with a health of on track, at risk or off track.
- **Customer requests:** who asked, linked to the issue, and told when it is done.
- **Delegation:** an agent working an issue on behalf of its assignee.

## The six things

Three gains over most trackers. Acceptance of an incoming ask is a recorded step. A status report is a dated post with an author, not a field someone overwrote. And the asker can be kept on the issue.

## Exits

In triage: accept, decline with a comment, mark as duplicate, snooze. Later: completed or cancelled. Issues untouched for a set time are closed automatically, which is announced in advance but is still an exit nobody chose for that issue.

## Speak to it

`https://api.linear.app/graphql`, with a query such as `{ issues(filter: { state: { type: { eq: "started" } } }) { nodes { identifier title assignee { name } state { name } updatedAt } } }`.

## Patterns frozen in

F12 (a person is the author), in the split between assignee and delegate. B5 (one who answers).

## Hollow use

A triage queue cleared by accepting everything. Project updates that say "on track" until the week of the deadline.

## Without it

All of it.

## Probes

None. Not exercised here.
