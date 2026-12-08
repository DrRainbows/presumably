# OPAL-RT

## Status

Recalled on 2026-11-26; known thinly. Not checked against the product.

## At a glance

- **Family:** 10, checking (hardware test).
- **Memory for:** real-time simulations of electrical power systems and power electronics, and the tests run against them.
- **Engine:** simulation of electrical networks fast enough to connect real protection relays, converters and controllers, down to steps of well under a microsecond on programmable logic.
- **Speak to it:** its own programs (RT-LAB for Simulink models, HYPERSIM for large grids), with a Python interface and the power industry's communication protocols.
- **Unlike its family:** the electrical grid's version of the test rig. Utilities and makers of inverters, chargers and drives use it to test a controller against a grid they could never be allowed to disturb for real.

## Made because

Founded in Montreal in 1997. A power grid cannot be taken down to see how a new relay or converter behaves in a fault, and its events are too fast for ordinary simulation hardware. A simulator fast enough to stand in for the grid lets the real device be tested, including with real power flowing through an amplifier.

## The six things

As the family. A result's basis includes the grid model used, which someone must be able to produce later.

## Probes

None. Not installed here. Read the family file.
