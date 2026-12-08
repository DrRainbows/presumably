# Sift

## Status

Recalled on 2026-11-26; known thinly. Not checked against the product.

## At a glance

- **Family:** 10, checking (test data).
- **Memory for:** high-rate telemetry from hardware under test or in operation, organized by asset and by run, with the rules it was checked against and the review of what the rules flagged.
- **Engine:** storing and querying very large time series; evaluating rules over them automatically; computed channels.
- **Speak to it:** a browser, and interfaces for sending data in and reading it out.
- **Unlike its family:** it treats the review of data after a test as work to be tracked: each flagged event has an assignee and a disposition, and a run ends with a report of which rules passed.

## Made because

Founded around 2022 in the Los Angeles area by engineers from a launch company's data systems. After a test, engineers there scrolled through thousands of channels looking for anything odd, and what they concluded stayed in their heads and in chat. Younger hardware companies had the same problem and no data team to build the answer.

## What it holds

- **Assets** (a vehicle, a test stand) and **runs** (a test or a flight, as a span of time).
- **Channels** with units and descriptions.
- **Rules:** expressions over channels. A rule that fires leaves an **annotation** on the data at that time.
- **Annotations** with an assignee, a state and comments, whether made by a rule or by a person.
- **Reports** per run, listing each rule and its outcome.

## The six things

A rule is an ask in executable form, and its annotations are reports against it. Who wrote the rule, and who closed each annotation with what reason, is kept. Which calibration and which software version the data came from is kept only if sent as metadata.

## Patterns frozen in

D9 (let a machine make the check that recurs), for looking at test data. E12 (a second pair of eyes), given a record.

## Hollow use

- Annotations closed in bulk before a readiness review.
- Rules that never fire because their thresholds are far from anything real.

## Without it

A plain record can hold rules and dispositions. Storing and searching the data itself is heavy computation.

## Probes

None. Not installed here; it is a hosted service.
