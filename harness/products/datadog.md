# Datadog

## Status

Recalled on 2026-11-26; known in outline. Not checked against an account. Every address below is a lead.

## At a glance

- **Family:** 13, operating and sustaining (running software services).
- **Memory for:** what a company's software and machines are doing: metrics, traces of requests, logs, and the monitors that watch them.
- **Engine:** an agent on each machine that sends data; storage and query; monitors that evaluate rules; and detection of unusual values.
- **Speak to it:** a REST interface with two keys in the headers, and a command line tool.
- **Unlike its family:** a hosted service since 2010 that put metrics, traces and logs in one place joined by shared tags. It is priced by machine, by custom metric and by volume of logs, and the bill is a known hazard.

## What it holds

- **Metrics** with tags. **Traces.** **Logs,** of which only some are indexed for search and the rest archived.
- **Monitors,** each in a state: OK, warn, alert, or no data.
- **Dashboards, objectives for service levels, incidents and notebooks.**

## Speak to it

- `https://api.datadoghq.com/api/v1/monitor` lists monitors.
- `https://api.datadoghq.com/api/v2/logs/events/search` searches logs.

Things an agent gets wrong:

- **Adding a tag with many distinct values** to a metric. Each combination is billed as a metric.
- **Searching for a log that was never indexed.**
- **Reading sampled traces as all traces.**

## The six things

"No data" is a state of its own. The monitor says it does not know, where many tools would show OK. G9 (unknown is a value).

## Hollow use

As the family's signs for software. Here in particular: hundreds of monitors in "no data" that nobody removes.

## Probes

None. It is a hosted service.
