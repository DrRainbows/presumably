# Xcelium

From Cadence.

## Status

Recalled on 2026-11-26; known thinly. Not checked against the product. Command names below are leads.

## At a glance

- **Family:** 10, checking (chip verification).
- **Memory for:** runs of a simulated chip design against tests, with logs, recorded signal waveforms and coverage.
- **Engine:** a logic simulator for the hardware description languages, running the design before it exists as silicon.
- **Speak to it:** a command line (`xrun`), log files, and a coverage database read by a companion tool.
- **Unlike its family:** one of the three simulators the chip industry runs on. Its vendor's planning tool ties each item of a written verification plan to the coverage numbers that show it was exercised.

## Made because

A chip cannot be patched after it is made, and a new set of manufacturing masks costs millions. So nearly everything is checked in simulation first, at a scale of thousands of machines running tests around the clock. More engineers verify a chip than design it.

## What it holds

- **A test:** a named scenario with a random seed. The same test with another seed is another run.
- **A log** per run, with errors and warnings in a fixed form and a summary of counts at the end.
- **Waveforms:** the value of every signal over time, for debugging a failure.
- **Coverage:** which lines, branches and signal toggles were exercised, and which of the conditions the engineers declared worth seeing did occur.
- **A verification plan** (in the planning tool): a tree of features, each mapped to the coverage that would show it was tested.

## The six things

The plan is the chip trade's form of "every ask says how it will be answered": a feature, then the measurable evidence. The seed is part of a result's basis: without it a failure cannot be reproduced.

## Hollow use

Coverage declared for what is easy to hit; a regression where the same few seeds run every night.

## Probes

None. Not installed here. Read the family file.
