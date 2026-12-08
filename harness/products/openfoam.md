# OpenFOAM

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Command names below are leads.

## At a glance

- **Family:** 5, detailed design and analysis (fluids and heat). Open source.
- **Memory for:** a flow simulation as a folder of text files: the mesh, the settings, and a sub-folder of results for each saved time.
- **Engine:** a library of solvers, each a separate command, for many kinds of flow.
- **Speak to it:** the files and the command line. There is no screen of its own; results are viewed in a separate open program.
- **Unlike its family:** free and entirely text, so a case can be kept in version control and built by a script. It exists in two main lines, maintained by different organizations, whose commands and files differ in detail.

## Made because

Written at a London university in the 1990s and opened in 2004. It gave researchers and companies a flow solver they could read, change and run on as many processors as they had without paying per core.

## What it holds

A case folder: `constant/` (mesh and physical properties), `system/` (`controlDict` for run control, `fvSchemes` and `fvSolution` for numerical settings), `0/` (starting and boundary values of each field), then one folder per saved time.

## Speak to it

`blockMesh` or `snappyHexMesh` make the mesh; `checkMesh` reports its quality; the solver is run by name (`simpleFoam` for steady incompressible flow); `postProcess` computes derived quantities. Which line and version is installed decides the exact names.

## The six things

None in the files, but every input is readable text, which is as transparent as analysis gets.

## Things an agent gets wrong

Mixing instructions from the two lines. Check which one first.

## Probes

None. Not installed here.
