# Simscape

From MathWorks. It runs inside [Simulink](simulink.md).

## Status

Recalled on 2026-11-26; known thinly. Simscape is installed on this machine (it appeared in the list of toolboxes that day) and was not exercised.

## At a glance

- **Family:** 5, detailed design and analysis (dynamics, control and simulation).
- **Memory for:** a physical system (mechanical, electrical, hydraulic, thermal) as a diagram of components joined by physical connections.
- **Engine:** it assembles and solves the equations of the whole network.
- **Unlike its family:** a Simulink signal flows one way, from output to input. A Simscape connection is a physical joint where quantities such as force and velocity balance in both directions, so a diagram looks like the machine. This is how the plant that a controller will act on is modelled beside the controller.

## Things an agent gets wrong

Treating a physical connection as a signal. The two kinds of line do not mix without converter blocks.

## Probes

None. Not exercised here.
