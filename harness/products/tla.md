# TLA+

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every command below is a lead.

## At a glance

- **Family:** 10, checking (analysis and proof). Open source.
- **Memory for:** a precise description of a design, usually of a concurrent or distributed system, and the properties it must always or eventually satisfy.
- **Engine:** a model checker that tries every reachable state of a small instance of the design and reports any sequence of steps that breaks a property.
- **Speak to it:** text files in its mathematical notation (or in a simpler algorithm notation that translates to it), and a Java program that checks them.
- **Unlike its family:** it checks the design, before any code exists. What it finds are flaws in the plan.

## Made because

Leslie Lamport devised it in the 1990s from his work on distributed algorithms, where correct-looking designs fail in rare orderings of events that no test will hit. Engineers at a large cloud provider reported in the 2010s that it had found serious faults in the designs of their storage systems, some needing thirty or more steps to reach, and its use spread among makers of databases and cloud services.

## What it holds

- **A specification:** the variables of the system, the initial condition, and the actions that can change the state.
- **Invariants:** conditions that must hold in every state. **Temporal properties:** things that must eventually happen.
- **A model:** values for the constants (three servers, two clients) that make the instance small enough to explore.
- **A counterexample:** the list of states from the start to the violation.

## The six things

An invariant is an ask on a design, stated exactly. A model checking run is a report whose basis is the model's size: "no violation with three servers" is what was shown.

## Speak to it

`java -jar tla2tools.jar -config <name>.cfg <name>.tla` runs the checker. The specification files are text and can be read directly.

## Same thing elsewhere

The code that implements the design. Nothing keeps the two in step, and the gap between a checked design and the running system is a mismatch of its own.

## Patterns frozen in

C9 (try it early where it is cheap) and E13 (meet the mismatch before it is written).

## Hollow use

A specification written after the system was built, to say one exists, and never checked again as the system changed.

## Without it

The specification is text. Exploring every state is computation.

## Probes

None. Not installed here, though Java is on this machine.
