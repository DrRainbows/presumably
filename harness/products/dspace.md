# dSPACE

A German company, and the name people give to its rigs and software together.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 10, checking (hardware test).
- **Memory for:** the set-up, the experiments and the automated tests of rigs that connect a vehicle control unit to a simulated vehicle.
- **Engine:** real-time simulation hardware; test automation; and a code generator that turns a control model into production code.
- **Speak to it:** each program has an automation interface, usually driven from Python, and there is an industry-standard interface for test rigs (ASAM XIL).
- **Unlike its family:** the standard in the car industry for testing control units in the loop. A supplier's test results are often expected in its formats.

## Made because

Founded in 1988 out of the University of Paderborn. Control engineers wanted to try a controller designed on a computer against real hardware the same day, and then to test the finished control unit against a simulated car. dSPACE sold the fast hardware and the software around it, and grew with the number of control units in a vehicle.

## What it holds

Several programs, each with its own files:

- **ConfigurationDesk:** how the rig's inputs and outputs are wired to the model.
- **ControlDesk:** experiments, with screens of instruments, recorded measurements and calibration values.
- **AutomationDesk:** test sequences and their results, with reports.
- **SYNECT:** data management across all of that: tests, variants, models, parameters.
- **TargetLink:** code generation from a Simulink model, with the evidence a safety assessor wants.
- **VEOS and SIMPHERA:** the same tests run with no hardware, on a computer or in a cloud.

Measurements are stored in the car industry's MDF format.

## The six things

As the family. Where SYNECT is in use, a test result is tied to the variant of the vehicle and the version of the model and the software, which is the basis most rigs fail to record.

## Hollow use

As the family, and: rigs booked solid for demonstrations and idle for testing; test sequences that pass because the model was tuned until they did.

## Without it

The records fit a plain record. Real-time simulation against real electronics needs hardware.

## Probes

None. Not installed here.
