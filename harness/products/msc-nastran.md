# MSC Nastran

From MSC Software, part of Hexagon.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. The card names below are leads.

## At a glance

- **Family:** 5, detailed design and analysis (structures).
- **Memory for:** a structure as a finite element model in a text deck, and the results of solving it.
- **Engine:** the finite element solver that aerospace structures have been certified with for half a century: static stress, vibration modes, buckling, dynamic response, aeroelasticity.
- **Speak to it:** the input deck, which is plain text; and result files in text, binary or HDF5 form, for which open readers exist.
- **Unlike its family:** its input format is the common tongue of structural analysis. Other programs read and write it, and loads and models pass between companies in it.

## Made because

NASA paid for it in the 1960s so that its contractors would stop writing a separate structural analysis program for each vehicle. The code was released publicly, and several companies sell descendants of it.

## What it holds

A deck in three parts: executive control (which solution: `SOL 101` is linear statics, `SOL 103` modes, `SOL 105` buckling), case control (which loads and constraints make up each subcase, and what to output), and bulk data. Bulk data is "cards", one per line in fixed columns:

- `GRID`: a node, with an id and coordinates.
- `CQUAD4`, `CTRIA3`, `CBAR`, `CHEXA`: elements joining nodes.
- `PSHELL`, `PBAR`, `PSOLID`: properties; `MAT1`, `MAT8`: materials.
- `SPC`: constraints. `FORCE`, `PLOAD4`, `GRAV`: loads.
- `RBE2`, `RBE3`: rigid and interpolating connections.

Results: displacements, element forces and stresses, by subcase, in the `.f06` text listing or the `.op2` binary.

## The six things

None. A deck carries numbers without sources. Which loads revision, which material allowables and which drawing revision it represents are in the analyst's report or in comments at the top of the file, if the analyst wrote any.

## Things an agent gets wrong

- **Units.** The solver has none. Mass must be in units consistent with force and length, and a deck in inches and pounds needs mass in an unusual unit that is easy to get wrong.
- Reading a stress without its subcase, its element's coordinate system, and whether it is at the centre or the corner.
- Trusting a run that printed warnings about near-singular stiffness.
- Fixed columns: a value shifted by one character is a different value.

## Same thing elsewhere

The same structure is a CAD model, a different mesh for thermal analysis, and a reduced model delivered to whoever analyses the whole vehicle.

## Hollow use

As the family's analysis signs. Particular here: a model inherited through several programs, with nobody left who knows why a region is meshed or constrained as it is.

## Without it

The deck is a plain record. The solver is the engine, and must be one that has been checked against known answers.

## Probes

None. Not installed here.
