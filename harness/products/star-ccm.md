# STAR-CCM+

Simcenter STAR-CCM+, from Siemens.

## Status

Recalled on 2026-11-26; known thinly. Not checked against the product.

## At a glance

- **Family:** 5, detailed design and analysis (fluids and heat).
- **Memory for:** a flow simulation in one file: geometry, mesh, physics, results, and the pipeline that connects them.
- **Engine:** a general flow solver with automatic meshing of complicated shapes.
- **Speak to it:** its simulation file (`.sim`), and Java macros that record and replay everything done in it.
- **Unlike its family:** the whole chain from imported CAD to result is kept as a pipeline, so that when the geometry changes the mesh and the solution can be regenerated without redoing the set-up. Vehicle and ship designers use it for that.

## The six things

None. The stored pipeline is basis in executable form: how this result is derived from that geometry.

## Probes

None. Not installed here. Read the [Fluent](fluent.md) file.
