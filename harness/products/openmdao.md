# OpenMDAO

From NASA Glenn Research Center.

## Status

Recalled on 2026-11-26; known thinly. Not checked against the product.

## At a glance

- **Family:** 5, detailed design and analysis (trade and optimization). Open source.
- **Memory for:** a design problem as Python code: components that compute outputs from inputs, the connections among them, and the design variables, objective and constraints.
- **Engine:** it solves the coupled system and computes how every output changes with every input, which lets an optimizer handle thousands of design variables.
- **Speak to it:** Python.
- **Unlike its family:** free, and built for problems where disciplines are tightly coupled: an aircraft wing whose shape, structure and loads must be found together. NASA's own aircraft and propulsion studies are built on it.

## The six things

Every variable is declared with a unit, and connecting two variables with incompatible units is an error. That is the family's cleanest handling of pattern C6.

## Probes

None. Not installed here. It installs with `pip install openmdao`.
