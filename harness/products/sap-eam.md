# SAP EAM

SAP's asset management, long called Plant Maintenance. Part of [SAP S/4HANA](sap-s-4hana.md).

## Status

Recalled on 2026-11-26; known thinly. Not checked against a system.

## At a glance

- **Family:** 13, operating and sustaining (assets and maintenance).
- **Memory for:** as [IBM Maximo](ibm-maximo.md): assets, the problems reported on them, and the work planned and done.
- **Unlike its family:** it is inside the resource planning system, so maintenance draws spares from the same stock and charges the same accounts with no interface.

## What it holds

Functional locations (where a thing does its job) and equipment (the thing that is fitted there now), kept apart, so a pump can be swapped and both histories stay true. Notifications and orders: a notification reports a problem, and an order plans and collects the work. Task lists, maintenance plans and measuring points.

## The six things

The notification and the order are two record types for two kinds of statement, a report and an ask. Many installations skip the notification and lose the report.

## Speak to it

Screens that only display: `IW23` (a notification), `IW33` (an order), `IE03` (equipment).

## Probes

None. Not installed here.
