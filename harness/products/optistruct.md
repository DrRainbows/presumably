# OptiStruct

From Altair, part of Siemens since 2025.

## Status

Recalled on 2026-11-26; known thinly. Not checked against the product.

## At a glance

- **Family:** 5, detailed design and analysis (structures).
- **Memory for:** a finite element model in a format close to Nastran's, and for an optimization, the shape it arrived at.
- **Engine:** a structural solver joined to optimization. Its best-known kind, topology optimization, starts from a block of material and removes whatever carries no load.
- **Unlike its family:** it proposes the design. Given loads, supports and a volume to work in, it returns the lightest shape that meets the limits, which a designer then turns into a makeable part.

## Made because

Released in the 1990s on research into optimal material layout. It changed how brackets, ribs and castings are designed, and later became the usual first step for parts made by additive manufacturing.

## The six things

An optimized shape answers to the load cases it was given and to nothing else. A load case that was left out is a way for the part to break, so the list of cases is the basis, and it belongs with the result.

## Probes

None. Not installed here. Read the [MSC Nastran](msc-nastran.md) file for the input format.
