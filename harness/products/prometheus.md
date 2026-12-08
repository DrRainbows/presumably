# Prometheus

Open source.

## Status

Recalled on 2026-11-26; known well. Not checked against a server; it is not installed here. Every address below is a lead.

## At a glance

- **Family:** 13, operating and sustaining (running software services).
- **Memory for:** numbers over time from running software and machines, each series named by a metric and a set of labels; and the alert rules over them.
- **Engine:** it fetches the current numbers from each target every few seconds, stores them, answers queries in its own language, and evaluates rules.
- **Speak to it:** its HTTP interface and query language. Default port 9090.
- **Unlike its family:** free, run on one's own machines, and the usual choice wherever [Kubernetes](kubernetes.md) is. It fetches from targets; they do not send to it. So it knows when a target has stopped answering.

## What it holds

- **Series,** kept locally for about two weeks by default. Longer history needs another store behind it.
- **`up`:** a series it writes itself, 1 when a fetch worked and 0 when it failed. It is a record of the watching.
- **Alert rules,** each inactive, pending (the condition is true but has not been for long enough) or firing.
- **In its companion, Alertmanager:** routing of alerts to people, grouping, and silences.

## Speak to it

- `/api/v1/query?query=up` runs a query.
- `/api/v1/targets`, `/api/v1/rules` and `/api/v1/alerts` list what it watches, its rules and what is firing.
- A query such as `rate(http_requests_total{status=~"5.."}[5m])` gives errors per second over five minutes.

Things an agent gets wrong:

- **Reading a counter directly.** Counters only rise; apply `rate`.
- **Expecting an alert on missing data.** A rule over a series that has vanished is silent. That needs `absent`.
- **Adding a label with many values.** Each value is a new series.

## Exits

A silence in Alertmanager must carry who made it, a comment and an end time. It is an accepted difference with an author, a reason and a clock, and the tool will not take it without all three.

## Patterns frozen in

C14 (the product keeps reporting), D9 (let a machine make the check that recurs), D7 (accepting a difference spends margin) in the form of the silence.

## Probes

None. Not installed here.
