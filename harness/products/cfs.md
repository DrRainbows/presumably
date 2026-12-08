# cFS

The core Flight System, from NASA Goddard Space Flight Center.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 5, detailed design and analysis (flight software frames and operating systems). Open source.
- **Memory for:** a spacecraft's flight software as a set of applications on a shared core, with tables of settings that can be changed in flight.
- **Engine:** a message bus between applications; services for time, events, tables and start-up; a layer that hides the operating system and the processor.
- **Speak to it:** it is C source code. In operation, through commands and telemetry defined by message id.
- **Unlike its family:** flown on many NASA missions over two decades, and free. A new mission reuses the core and the standard applications and writes only what is particular to it.

## Made because

NASA's Goddard centre wrote the same flight software again for each spacecraft until, in the 2000s, it extracted the common parts. Releasing it publicly let universities, companies and other agencies build on flight-proven code.

## What it holds

- **The core:** executive services, the software bus, event services, time services, table services.
- **Standard applications:** a scheduler, housekeeping collection, data storage, file transfer, stored command sequences, a limit checker that watches telemetry values and reacts, and a health monitor.
- **Messages** in the space packet format. A bit in every header says whether the packet is a command or telemetry.
- **Tables:** settings kept apart from code, loaded and validated at run time.
- **Events:** short text reports from applications, each with an id and a type.

## The six things

The packet header marks kind at the lowest level there is: one bit separates an ask (a command) from a report (telemetry). Every command and every telemetry packet has an id, a sequence count and, for telemetry, a time.

## Same thing elsewhere

The ground system needs the same definitions of commands and telemetry as the flight software. Kept by hand in two places they drift, and a standard exists for writing them once in a machine-readable sheet.

## Patterns frozen in

C15 (everything is a version of something older), made deliberate: reuse as the design. G1 (shall, will, is), in a header bit.

## Without it

It is code that must run on the vehicle. An assistant can read and write it, and cannot stand in for it.

## Probes

None. Not installed here. It builds without an account.
