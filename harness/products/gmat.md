# GMAT

The General Mission Analysis Tool, from NASA Goddard Space Flight Center.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product: it is not installed on this machine.

## At a glance

- **Family:** 5, detailed design and analysis (flight and orbit). Open source.
- **Memory for:** a mission as a script: spacecraft, propagators, burns, targets, and the sequence of events.
- **Engine:** orbit propagation with detailed force models, and solvers that find the manoeuvres needed to reach a target.
- **Speak to it:** its script, which is plain text, run in the program or from the command line.
- **Unlike its family:** free, and flown. NASA has used it to design and operate real missions, and publishes the test evidence for it. An agent can run a trajectory with it.

## Made because

NASA and industry partners built it from the early 2000s so that mission design would not depend on tools whose internals nobody outside could examine.

## What it holds

A script in two parts. First the resources: `Create Spacecraft`, `Create Propagator` with its force model, `Create ImpulsiveBurn`, `Create DifferentialCorrector`, report and plot definitions. Then the mission sequence between `BeginMissionSequence` and the end: `Propagate`, `Maneuver`, and `Target` loops with `Vary` and `Achieve` commands.

## The six things

None in the script, but every input is stated in it: the epoch, the initial state and its coordinate system, the gravity model, the drag model. A script is the full basis of its result.

## Things an agent gets wrong

Giving a state without its coordinate system and epoch format. The same six numbers mean different orbits in different frames.

## Without it

The script is a record. The propagation must be computed by something that has been checked, and this has been.

## Probes

None. Not installed here. It installs without an account.
