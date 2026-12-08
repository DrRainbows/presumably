# Rapita

Rapita Systems, and its Rapita Verification Suite (RVS).

## Status

Recalled on 2026-11-26; known thinly. Not checked against the product.

## At a glance

- **Family:** 10, checking (software for certified code).
- **Memory for:** measurements taken from embedded software running on its real processor: how long each piece of code took, and which code ran.
- **Engine:** timing analysis from measurement, giving the longest time a task was seen to take and an estimate of the worst case; coverage on the target; analysis of how programs on a multi-core processor slow each other down.
- **Speak to it:** its own programs. Details not known.
- **Unlike its family:** its evidence is measured on the real hardware. For timing, that is a report from the world, where the alternative tools reason from a model of the processor.

## Made because

A spin-out in 2004 from a university real-time systems group in York, England. Avionics software must show that every task finishes in time, always. Modern processors, with caches and several cores, made that impossible to work out on paper, and certifiers began asking for evidence about multi-core interference.

## The six things

Basis is the measurement set-up: which hardware, which software build, which test scenarios drove the code. A worst-case figure is only as good as the scenarios that were run.

## Probes

None. Not installed here. Read the family file.
