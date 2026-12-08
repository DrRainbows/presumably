# BMC Helix

The successor to BMC Remedy.

## Status

Recalled on 2026-11-26; known thinly. Not checked against the product.

## At a glance

- **Family:** 7, planning and tracking work (workflow and service desks).
- **Memory for:** as [ServiceNow](servicenow.md): incidents, problems, changes, work orders, requests and a configuration database.
- **Engine:** workflow; and reconciliation in its configuration database.
- **Speak to it:** a REST interface that addresses records through named forms.
- **Unlike its family:** the original configurable ticketing platform, from 1990, still entrenched in governments, telephone companies, banks and defense. Its configuration database keeps what each discovery source reported in a separate data set, and builds the trusted one by rules that say which source wins for each attribute.

## What it holds

Tickets with ids that begin with their kind (`INC`, `CRQ`, `PBI`, `WO`), a status, and a **status reason** that says why a ticket is pending or how it was resolved. Data sets in the configuration database, and precedence rules for merging them.

## The six things

Its reconciliation is a formal answer to a question the theory raises: when several copies disagree, which is believed. Here that is a configured rule per attribute, on record.

## Probes

None. Not installed here. Read the ServiceNow file for the kind of tool.
