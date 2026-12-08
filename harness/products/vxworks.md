# VxWorks

From Wind River.

## Status

Recalled on 2026-11-26; known thinly. Not checked against the product.

## At a glance

- **Family:** 5, detailed design and analysis (flight software frames and operating systems).
- **Memory for:** nothing an agent reads as records. It is the operating system under flight and control software.
- **Engine:** a real-time kernel: tasks with fixed priorities, and guarantees about how soon the most urgent one runs.
- **Speak to it:** a development environment, and on a running system a shell in which kernel functions are called by name.
- **Unlike its family:** the commercial real-time operating system of aerospace since the late 1980s: Mars rovers, airliners, launch vehicles. A partitioned edition keeps applications of different criticality from affecting each other, and comes with the evidence a certifier needs.

## Made because

Embedded computers in the 1980s each had a home-made scheduler. A company in California sold one that was dependable and came with tools, and it became the default for machines that must respond on time.

## Same thing elsewhere

One story from it is worth keeping. A Mars lander in 1997 kept resetting itself. Its makers reproduced the fault on an identical unit on the ground from the lander's own telemetry, found a known scheduling trap, and fixed it by changing one setting from Earth. That is pattern C14 (the product keeps reporting) paying off.

## Probes

None. Not installed here.
