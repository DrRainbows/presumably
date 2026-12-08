# Zendesk

## Status

Recalled on 2026-11-26; known in outline. Not checked against an account. Every address below is a lead.

## At a glance

- **Family:** 13, operating and sustaining (field service and customer support).
- **Memory for:** customers' requests and the conversation on each: who asked, who is handling it, its state, and how long it has waited.
- **Engine:** routing by rules, clocks for first reply and for resolution, canned replies, and a help centre of articles.
- **Speak to it:** a REST interface.
- **Unlike its family:** founded in Denmark in 2007 and the best known help desk. Simple enough to start in an afternoon.

## What it holds

Tickets with a requester, an assignee, a group, a priority and a type (question, incident, problem, task). Every change to a ticket is kept. A closed ticket can no longer be edited.

## The six things

Its statuses say whose move it is:

- **New** and **open:** the company's move.
- **Pending:** the customer's move. The resolution clock stops.
- **On hold:** a third party's move.
- **Solved,** then **closed** some days later if the customer does not object.

Few tools on the registry store whose move it is. And "solved, unless you object" is acceptance by silence, with a time limit.

## What it answers

An incident ticket can be linked to a problem ticket. Solving the problem solves every incident linked to it: many reports, one cause.

## Speak to it

- `https://<name>.zendesk.com/api/v2/search.json?query=type:ticket status:open`
- `/api/v2/tickets/<id>/audits.json` gives the history of one ticket.

Things an agent gets wrong: tickets are full of personal data. Replying or changing a status is an act the customer sees.

## Hollow use

Tickets set to pending to stop the clock. Solved by a standard reply and reopened the next day.

## Patterns frozen in

F3 (a promise has a name and a date), as the clocks. E8 (the measure becomes the goal), as their abuse.

## Probes

None. It is a hosted service.
