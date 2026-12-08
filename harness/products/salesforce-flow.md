# Salesforce Flow

The automation builder inside Salesforce.

## Status

Recalled on 2026-11-26; known thinly. Not checked against an organization. Object names below are leads.

## At a glance

- **Family:** 7, planning and tracking work (the skeleton sold bare).
- **Memory for:** automations on Salesforce records: what happens when a record is created or changed, guided screens, scheduled actions, and approval processes.
- **Engine:** it runs the flows. Its assistants' abilities are, underneath, flows they are allowed to call.
- **Speak to it:** Salesforce's query language. Flow definitions and approval history are objects that can be queried.
- **Unlike its family:** it acts on the customer, sales and service records that the rest of the company's front office already lives in. It replaced two older automation tools that were retired at the end of 2025.

## What it holds

Flow definitions with versions, one of them active. Running and paused instances. For approvals: the process, each step, who it is waiting on, and who approved or rejected with what comment.

## The six things

Approval history is a queryable record: who decided what, when, about which record.

## Probes

None. Not exercised here. See the Salesforce file when written.
