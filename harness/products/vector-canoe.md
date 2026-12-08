# Vector CANoe

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 10, checking (hardware test).
- **Memory for:** the traffic on a vehicle's networks, the simulation of every control unit that is not present, and tests of the ones that are.
- **Engine:** simulating the rest of the vehicle's network from its description files, so one control unit can be tested alone; decoding raw messages into named signals.
- **Speak to it:** a COM interface, its own scripting language (CAPL), and a version without windows for automated builds. Its description and log files can be read by open libraries.
- **Unlike its family:** the standard tool for vehicle networks. Its description file for the CAN bus, the DBC file, became the de facto way to say what the messages on a vehicle bus mean.

## Made because

Vector, founded in Stuttgart in 1988, grew with the CAN bus. A control unit cannot be tested without the other units it talks to, and those arrive from other suppliers months later. Simulating them from the agreed description of the network let each supplier test alone, against the same description everyone else used.

## What it holds

- **Network descriptions:** DBC for CAN, LDF for LIN, and XML formats for FlexRay and Ethernet. Each names the messages, the signals inside them, their scaling and units, and who sends and receives.
- **A configuration:** which nodes are real, which simulated, with panels and scripts.
- **Test modules** with test cases and verdicts, and a report per run.
- **Logs** of bus traffic, in a compact binary format or as text, with a time stamp per message.
- **Diagnostic descriptions:** the requests a workshop tester can make of a control unit.

## The six things

The network description is an agreement at a cut between suppliers (pattern B2), and it is versioned by whoever owns the vehicle's architecture. A log's basis is the description file used to decode it; decode with the wrong version and the signals are wrong without any error.

## Speak to it

For an agent the useful route is the files: a DBC file is text, and open Python libraries read it and decode logs with it. Driving the program itself goes through its COM interface on Windows.

## Hollow use

- Tests passing against simulated partners that behave better than the real ones will.
- Logs kept with no note of which description file and which software version they belong to.

## Without it

The description and the logs are records. Being on the bus in real time needs hardware.

## Probes

None. Not installed here.
