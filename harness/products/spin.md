# SPIN

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every command below is a lead.

## At a glance

- **Family:** 10, checking (analysis and proof). Open source.
- **Memory for:** a model of concurrent processes that exchange messages, and the properties it must satisfy.
- **Engine:** a model checker that explores every interleaving of the processes and reports any that deadlocks, breaks an assertion or violates a stated property over time.
- **Speak to it:** a text file in its modelling language and a short sequence of commands.
- **Unlike its family:** one of the oldest model checkers in practical use, from a telephone company's research laboratory, later maintained at a NASA laboratory and applied to spacecraft flight software.

## Made because

Written from the 1980s at Bell Labs to check the protocols of telephone switches, where rare orderings of messages caused faults that testing never reproduced. Its author later led a reliability laboratory for flight software and wrote a well-known list of ten rules for safety-critical code.

## What it holds

- **A model** in the Promela language: processes, channels, and choices that may go either way.
- **Properties:** assertions, and statements such as "every request is eventually acknowledged".
- **A trail file,** written when a violation is found, which replays the offending sequence step by step.

## Speak to it

`spin -a <model>` writes a checker as a C program. Compile and run it. If it finds a violation, `spin -t -p <model>` replays the trail.

## The six things

As [TLA+](tla.md). The model is a hand-made abstraction of the real software, and whether it matches is a separate question.

## Probes

None. Not installed here.
