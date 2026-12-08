# Thermal Desktop

From C&R Technologies, part of Ansys. Its solver is SINDA/FLUINT.

## Status

Recalled on 2026-11-26; known thinly. Not checked against the product.

## At a glance

- **Family:** 5, detailed design and analysis (fluids and heat).
- **Memory for:** a spacecraft's thermal model: surfaces and solids as a network of nodes and conductors, their optical properties, the orbit and attitude, the heaters and their control, and the temperatures predicted for each case.
- **Engine:** radiation exchange between surfaces and with the sun and planet, by tracing rays; and a network solver for temperatures over an orbit.
- **Speak to it:** it runs inside AutoCAD. The solver's input is text, and there is a programming interface.
- **Unlike its family:** the standard thermal tool of United States spacecraft programs. Thermal models are exchanged between a spacecraft maker and the makers of its instruments in this form.

## The six things

None in the file. Spacecraft thermal practice carries explicit margins between the predicted temperature, the temperature a unit is accepted at, and the temperature its design was qualified at. The model's predictions are one end of that stack, and the cases run (hot and cold, start and end of life) are the basis.

## Patterns frozen in

D7 (accepting a difference spends margin), with the margins set by standard.

## Probes

None. Not installed here.
