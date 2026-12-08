# Astrée

Sold by AbsInt, Saarbrücken. Developed at the École normale supérieure in Paris.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 10, checking (software for certified code; analysis and proof).
- **Memory for:** the list of places in C or C++ code where a run-time error could not be ruled out.
- **Engine:** the same kind of mathematical analysis as [Polyspace](polyspace.md) Code Prover, tuned for control software so that it raises very few false alarms.
- **Speak to it:** a desktop program and a batch mode driven by project files.
- **Unlike its family:** an empty list is a proof. It was built for one customer's flight control software and reached zero alarms on it.

## Made because

The inventors of the underlying technique, with colleagues, built it from 2001 for Airbus, to prove that the primary flight control software of its airliners could never divide by zero, overflow or read outside an array. Earlier analysers raised thousands of false alarms on such code, and each one cost an engineer's time. A German company with its own line of analysis tools for embedded software sells it, alongside a tool that proves worst-case timing from a model of the processor and a C compiler that is itself proven correct.

## What it holds

- **Alarms:** each a place and a kind of possible error.
- **Directives** written into the code or the project that tell the analysis what it may assume, such as the range of a sensor input. Each is an ask on the world outside the software.
- **Comments on alarms** marking those examined and found harmless.

## The six things

As Polyspace: the result is a proof with a stated basis, and the basis is the list of assumptions.

## Hollow use

Assumptions added until the alarms disappear, with nobody checking that the hardware honours them.

## Without it

As Polyspace.

## Probes

None. Not installed here.
