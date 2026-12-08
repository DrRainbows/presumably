# Zemax OpticStudio

Part of Ansys since 2021.

## Status

Recalled on 2026-11-26; known thinly. Not checked against the product.

## At a glance

- **Family:** 5, detailed design and analysis (fields and optics).
- **Memory for:** an optical system as a table of surfaces: each with a radius, a thickness to the next, a material and an aperture.
- **Engine:** ray tracing through the table; optimization of the surfaces against a merit function; and tolerancing, which predicts performance over the spread of manufacturing errors.
- **Speak to it:** its lens file, a macro language, and a programming interface.
- **Unlike its family:** the most widely used lens design program. Its lens data table is how optical designs are written down and passed around.

## The six things

Its tolerance analysis is a clear case of an ask being worked out from the want: given the image quality needed, what tolerance must each surface hold, at what yield. The merit function is the designer's statement of what "good" means, and it travels with the file.

## Patterns frozen in

C16 (the ask is settled between the want and the means): tolerances are set by trading performance against what a shop can make.

## Probes

None. Not installed here.
