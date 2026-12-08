# Grafana

Open source, with a hosted form.

## Status

Recalled on 2026-11-26; known well. Not checked against a server; it is not installed here. Every address below is a lead.

## At a glance

- **Family:** 13, operating and sustaining (running software services), and 1, direction.
- **Memory for:** dashboards: panels, each with a query against some other store, and alert rules over the same queries.
- **Engine:** it sends each panel's query to the data source and draws the answer.
- **Speak to it:** an HTTP interface with a token. Default port 3000. A dashboard is a JSON document.
- **Unlike its family:** it holds none of the data. It reads [Prometheus](prometheus.md), [Loki](loki.md), [Elastic](elastic.md), databases and cloud monitors alike, which made it the common front for all of them.

## Speak to it

- `/api/search` lists dashboards; `/api/dashboards/uid/<uid>` returns one.
- Dashboards and alert rules can be kept as files and loaded at start, so they can live under version control.

Things an agent gets wrong:

- **Reading a picture as data.** A panel shows what its query asks, over the chosen time range and step. A setting can join points across a gap, so that missing data looks like a flat line.
- **Assuming two panels agree.** Each has its own query.

## Hollow use

Dashboards by the hundred, made once, opened never. Counts of views are kept and say which.

## Patterns frozen in

F5 (one picture everyone can see).

## Probes

None. Not installed here.
