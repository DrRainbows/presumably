# Splunk

Owned by Cisco since 2024.

## Status

Recalled on 2026-11-26; known in outline. Not checked against a system.

## At a glance

- **Family:** 13, operating and sustaining (running software services), and 12, risk, safety, reliability.
- **Memory for:** any text that machines write, indexed by time: logs of servers, applications, networks and security devices.
- **Engine:** a search language of its own, in which a search is a pipeline of steps; saved searches that run on a schedule and alert.
- **Speak to it:** its search language, and a REST interface.
- **Unlike its family:** since 2003 the general store for machine data, and the base of many security operations centres. It is priced by the volume taken in each day, so companies decide what not to log by cost.

## What it holds

Events in indexes. Each event is a line of raw text with a time, a host, a source and a source type. Fields are mostly extracted when a search runs, by rules that someone saved. Saved searches, alerts, dashboards and those extraction rules are its "knowledge objects".

## Speak to it

A lead: `index=web status=500 | stats count by host` counts server errors by host.

Things an agent gets wrong:

- **Assuming a field exists.** The meaning of a line is in an extraction rule, and a rule may be private to one user or wrong.
- **Searching all time.** Searches cost, and some installations bill by the work done.
- **Copying results out.** Logs hold personal data and secrets.

## Hollow use

Data taken in that nobody searches. A security console with thousands of alerts unread.

## Probes

None. Not installed here.
