# Jira Service Management

From Atlassian. Built on [Jira](jira.md), which describes the issue, its interface and its query language.

## Status

Recalled on 2026-11-26; known in outline. Not checked against a site. Every address below is a lead.

## At a glance

- **Family:** 7, planning and tracking work (workflow and service desks).
- **Memory for:** requests from customers and employees, as Jira issues with what a service desk adds: a requester outside the team, promised response and resolution times, approvals, and a satisfaction rating.
- **Engine:** service level clocks with rules for starting, pausing and stopping.
- **Speak to it:** Jira's interface plus a service desk interface for requests, their clocks, their approvals and their comments.
- **Unlike its family:** it puts the asker in the record. The customer is a separate kind of user who sees a portal, the public comments, and a simplified status.

## What it holds

- **Request types:** the forms a customer sees, each mapped to an issue type.
- **Customers and organizations.**
- **Service level agreements:** time to first response and time to resolution, with a calendar.
- **Approvals:** a step in the workflow where named approvers approve or decline.
- **Public and internal comments.**
- **A satisfaction rating** asked of the customer on resolution, with a comment.
- **Queues** defined by queries, a knowledge base, and an asset register.

## The six things

It adds to Jira three of the things Jira lacks: the asker, a date the answer is owed by, and the asker's verdict.

## Exits

As Jira, and the customer can reopen a resolved request for a period before it closes.

## Speak to it

Under `/rest/servicedeskapi/`: `servicedesk`; `request/<key>`; `request/<key>/sla`; `request/<key>/approval`; `request/<key>/comment?public=true`.

## Hollow use

As [ServiceNow](servicenow.md): clocks paused on "waiting for customer", requests resolved to meet the target and reopened.

## Probes

None. Not exercised here.
