# OpenTelemetry

An open standard with open-source software around it.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the software; none of it is installed here.

## At a glance

- **Family:** 13, operating and sustaining (running software services), and 18, integration and data.
- **Memory for:** nothing. It defines how software emits traces, metrics and logs, and carries them to whatever store is chosen.
- **Engine:** libraries for each programming language, a wire format, and a collector that receives, processes and forwards.
- **Unlike its family:** an agreement, formed in 2019 from two earlier ones. Every vendor in this family accepts its format, so a program is instrumented once and the store can be changed.

## What it fixes

- **Names.** Agreed names for common attributes, so that "which service" and "which HTTP method" are spelled one way everywhere.
- **An identifier that travels.** A trace identifier is passed from service to service in a standard header, so every record of the work done for one request carries the same number, across teams and companies.

## Patterns frozen in

A9 (a standard cut makes a market). G3 (a name that does not change), for one piece of work. F8 (line of sight to the want): any record leads back to the request it served.

## Probes

None. Not installed here.
