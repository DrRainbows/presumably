# VeriStand

From NI (National Instruments), part of Emerson.

## Status

Recalled on 2026-11-26; known thinly. Not checked against the product.

## At a glance

- **Family:** 10, checking (hardware test).
- **Memory for:** the configuration of a real-time test rig: which simulation models run on it, which physical inputs and outputs connect to which model signals, what stimulus is applied, and which alarms guard it.
- **Engine:** running simulation models in real time against real hardware, so a controller under test believes it is connected to the real machine.
- **Speak to it:** a configuration file, a .NET interface and a Python package. Data is logged to TDMS files.
- **Unlike its family:** configuration, not programming. It joins NI's real-time hardware to models that come from elsewhere, usually Simulink.

## Made because

Testing a control unit against the real engine, aircraft or battery is slow, costly and sometimes dangerous. A rig that simulates the machine in real time lets the unit be tested on a bench, including the faults nobody would cause on purpose in the real thing. NI built this to sell its hardware for such rigs without each customer writing the glue.

## What it holds

A system definition (the rig's hardware, channels, models and the mapping between them), stimulus profiles and real-time sequences, alarms with actions, calculated channels, and screens for the operator.

## The six things

As the family. The basis of any result from such a rig includes the model that stood in for the world, and its version. That is rarely recorded with the result.

## Probes

None. Not installed here. Read the family file.
