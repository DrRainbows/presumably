# Honeycomb

## Status

Recalled on 2026-11-26; known thinly. Not checked against an account.

## At a glance

- **Family:** 13, operating and sustaining (running software services).
- **Memory for:** one wide record for each piece of work a service did: a request, with hundreds of fields about who asked, what ran, how long each part took and what version served it.
- **Engine:** fast grouping and filtering by any field, however many distinct values it has; and a comparison that says how the slow or failed requests differ from the rest.
- **Unlike its family:** founded in 2016 by engineers who argued that predefined metrics and dashboards answer only the questions someone thought of in advance. Its form is made for the fault nobody foresaw.

## Patterns frozen in

G2 (one fact, one sentence): one event per unit of work, with everything known about it, in place of separate numbers, lines and traces to be joined later.

## Probes

None. It is a hosted service.
