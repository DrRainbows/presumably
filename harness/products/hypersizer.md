# HyperSizer

From Collier Aerospace.

## Status

Recalled on 2026-11-26; known thinly. Not checked against the product.

## At a glance

- **Family:** 5, detailed design and analysis (structures).
- **Memory for:** the sizing of an aerospace structure: for every panel and beam, the candidate designs, the loads on it, each failure mode checked, and the margin for each.
- **Engine:** it takes internal loads from a finite element model and checks each component against dozens of closed-form failure methods (buckling, crippling, strength of joints and laminates), then picks the lightest design that passes them all.
- **Speak to it:** its own database, with a scripting interface.
- **Unlike its family:** it writes the margin table. It grew out of NASA structural sizing codes and is used on launch vehicles, spacecraft and composite airframes, where the report expected is a margin of safety for every failure mode of every part.

## The six things

It is the one place in this family where "which result answers which requirement" is a table the tool keeps: component, load case, failure mode, margin.

## Patterns frozen in

D7 (accepting a difference spends margin), with the margins listed.

## Probes

None. Not installed here.
