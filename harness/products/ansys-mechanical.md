# Ansys Mechanical

From Ansys, part of Synopsys since 2025.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 5, detailed design and analysis (structures).
- **Memory for:** a structural or thermal analysis as a project: geometry, mesh, materials, loads, solver settings and results, in a tree.
- **Engine:** a general finite element solver, linear and nonlinear, from one of the oldest vendors.
- **Speak to it:** a scripting language inside the solver (APDL) and Python packages that drive the solver and read its results without the screen.
- **Unlike its family:** the commonest general-purpose analysis program outside aerospace's Nastran tradition. Its project schematic shows each analysis as a chain of cells (geometry, model, set-up, solution, results) and marks which are out of date when something upstream changes.

## Made because

Founded in Pennsylvania in 1970 by an engineer who had written analysis code for nuclear reactors. It grew by adding, and buying, solvers for every branch of physics.

## What it holds

A project (`.wbpj`) with systems linked to each other, so that a thermal result can feed a structural analysis. Inside one system: the tree of geometry, connections, mesh, loads and results. The solver's own input is a text file of commands.

## The six things

None beyond the file. The out-of-date marks on the project schematic are a suspect flag for analyses: this result was computed from inputs that have since changed.

## Patterns frozen in

The stale-result mark is the family's nearest thing to a link from an analysis to what it depends on.

## Hollow use

As the family's analysis signs. Particular here: default mesh and default contact settings accepted because the program produced a picture.

## Probes

None. Not installed here.
