# Abaqus

From Dassault Systèmes.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 5, detailed design and analysis (structures).
- **Memory for:** a finite element model in a keyword text file, and a results database.
- **Engine:** two solvers: one for static and slow problems, one for fast events such as impact. Strong on what linear analysis cannot do: contact, large deformation, rubber, plasticity, failure.
- **Speak to it:** the input file (`.inp`), which is text with lines beginning `*`; Python, which is its scripting language throughout; and the results database (`.odb`), read through its Python interface.
- **Unlike its family:** the usual choice when the problem is nonlinear. Everything its screens do can be recorded and replayed as a Python script.

## Made because

Founded in Rhode Island in 1978 by researchers who wanted a general solver for nonlinear mechanics. It became the reference for problems where parts touch, bend far or yield.

## What it holds

In the input file: `*NODE`, `*ELEMENT`, `*MATERIAL` with its behaviours, `*STEP` blocks each with loads, boundary conditions and output requests. In the results database: field output (stress, strain, displacement at chosen times) and history output (a quantity over time).

## The six things

None. The step structure does record the order in which loads were applied, which matters for nonlinear results.

## Things an agent gets wrong

Reading a result from the last increment of a step that did not converge. The status and message files say whether it finished.

## Hollow use

A nonlinear run that stopped early, with pictures taken from the last frame it reached.

## Without it

As [MSC Nastran](msc-nastran.md).

## Probes

None. Not installed here.
