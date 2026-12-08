# Loki

Open source, from the makers of [Grafana](grafana.md).

## Status

Recalled on 2026-11-26; known thinly. Not checked against a server.

## At a glance

- **Family:** 13, operating and sustaining (running software services).
- **Memory for:** log lines, grouped into streams by a few labels.
- **Engine:** it indexes only the labels and stores the text compressed in cheap storage. A search picks streams by label and then scans their text.
- **Speak to it:** its HTTP interface and a query language modelled on that of [Prometheus](prometheus.md). A lead: `{app="api"} |= "error"`.
- **Unlike its family:** cheap to keep and slow to search widely, by design. The trade is the opposite of [Elastic](elastic.md), which indexes every word.

## Things an agent gets wrong

Searching a long period for a phrase with no narrowing label. It reads everything.

## Probes

None. Not installed here.
