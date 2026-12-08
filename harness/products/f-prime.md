# F Prime

Written F´. From NASA's Jet Propulsion Laboratory.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 5, detailed design and analysis (flight software frames and operating systems). Open source.
- **Memory for:** flight software as components with typed ports, and one model from which the code, the ground system's dictionaries and the documentation are all generated.
- **Engine:** a code generator and a small component framework in C++, with a ground system for commanding and viewing telemetry.
- **Speak to it:** its modelling language (FPP), which is text, and command-line tools that generate and build.
- **Unlike its family:** made for small spacecraft and instruments. It flew on the Mars helicopter. Because the ground dictionaries come from the same model as the flight code, the two cannot disagree about what a command or a telemetry channel means.

## What it holds

- **Components,** each declaring its ports, commands, telemetry channels, events and parameters.
- **A topology:** which port of which component connects to which.
- **Events** with a severity: diagnostic, activity low and high, warning low and high, fatal.
- **Dictionaries** for the ground: every command, channel and event with its id and type.

## The six things

An event is a typed report with a severity fixed where it is defined. Commands and telemetry are distinct declarations.

## Patterns frozen in

G8 (point, do not copy) and G7 (computed, not stored): one definition, and every copy generated from it.

## Without it

As [cFS](cfs.md).

## Probes

None. Not installed here. It installs with `pip install fprime-tools`.
