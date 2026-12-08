# VectorCAST

From Vector Informatik, which bought Vector Software in 2017.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Command names below are leads.

## At a glance

- **Family:** 10, checking (software for certified code).
- **Memory for:** unit and integration tests of embedded C, C++ and Ada, the code coverage they achieved, and the reports a certifier asks for.
- **Engine:** it reads the source, builds the test harness around each unit (stand-ins for what the unit calls, a driver to call it), runs the tests on a computer or on the real processor, and measures coverage down to the strictest level the standards ask for.
- **Speak to it:** command-line programs (`clicast`, `manage`) and a Python interface.
- **Unlike its family:** sold with a qualification kit, which is the evidence that the tool itself can be trusted, as the airborne and vehicle standards require of any tool whose output replaces a human check.

## Made because

An American company founded in 1990 automated what avionics software teams did by hand: writing stubs and drivers for each unit and proving that the tests exercised every decision in the code. The standards required that evidence, and writing it by hand could cost more than writing the software.

## What it holds

- **Environment:** one unit or group of units under test, with its built harness.
- **Test cases:** input values and expected values for each function, kept as data, with links to requirement ids.
- **Results** per test, and **coverage** per line, branch and condition, including modified condition/decision coverage.
- **Projects** that run many environments across compilers and targets.
- **Reports** laid out for the standards.

## The six things

As the family. The link from test case to requirement is a field, and the reports print it, because the standard asks for it.

## Hollow use

- Test cases generated automatically to reach coverage, with expected values taken from what the code returned.
- Coverage holes "justified" in bulk as unreachable.

## Without it

Tests and results fit a plain record. Measuring coverage on the real processor, and the evidence that the tool can be trusted, do not.

## Probes

None. Not installed here.
