# Typhoon HIL

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 10, checking (hardware test).
- **Memory for:** models of power electronics and small grids, and automated tests of the controllers connected to them.
- **Engine:** its own real-time simulation hardware and its own model editor, made to work together.
- **Speak to it:** Python. Its test framework is built on pytest, so tests are ordinary Python files and results are ordinary test reports.
- **Unlike its family:** it brought the software habit of automated tests on every change to the engineers who write control code for inverters, chargers and microgrids.

## Made because

Founded in 2008 by engineers from Serbian and Swiss universities. Makers of solar inverters and chargers must show compliance with grid rules that differ by country and change often, and they tested by hand on real power hardware. A bench simulator with tests written as code let them rerun the whole compliance set after each change to the controller.

## What it holds

- A **schematic** of the power stage, compiled to run on the simulator.
- **Tests** as Python functions that set conditions, capture signals and assert on them.
- **Reports** per run, with captured waveforms attached to each test.

## The six things

Tests in a repository get who, when and review from version control. A captured waveform attached to each result is a better basis than a bare verdict.

## Patterns frozen in

D9 (let a machine make the check that recurs), carried into a trade that tested by hand.

## Without it

Tests and results fit a plain record. Simulating power electronics in real time against a real controller needs hardware.

## Probes

None. Not installed here.
