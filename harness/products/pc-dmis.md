# PC-DMIS

From Hexagon.

## Status

Recalled on 2026-11-26; known thinly. Not checked against the product.

## At a glance

- **Family:** 8, making (measurement), and 10, checking.
- **Memory for:** a measurement routine for a coordinate measuring machine, and for each part measured, the result of every characteristic: nominal, tolerance, measured value, deviation.
- **Engine:** it drives the machine's probe over the part, fits features to the points taken, and evaluates the tolerances from the drawing or model.
- **Speak to it:** a desktop program with a scripting interface. Reports are documents, and results can be exported for statistics.
- **Unlike its family:** the most widely used program for these machines.

## Things an agent gets wrong

Treating a measured value as a plain fact. It depends on how the part was aligned, how the probe was calibrated, how many points were taken and which rule fitted the feature to them. Two correct routines can disagree on the same part.

## Patterns frozen in

C6 (which definition, which unit, as of when). C3 (every ask says how it will be answered): the routine is the "how" for each tolerance on the drawing.

## Probes

None. Not installed here.
