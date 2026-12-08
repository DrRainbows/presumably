# Altium Designer

From Altium, part of Renesas since 2024. Its hosted workspace is Altium 365.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 5, detailed design and analysis (electronics).
- **Memory for:** a circuit board design: the schematic, the layout, the component library, the bill of materials and the files sent for fabrication.
- **Engine:** rule checking of the schematic and the layout; routing; keeping schematic and board in step.
- **Speak to it:** its project files, scripting inside the program, and the fabrication outputs. The hosted workspace adds a web view with comments and a Git-based history.
- **Unlike its family:** the commonest board design tool in small and mid-sized companies, one program from schematic to output. Its hosted workspace shows what changed between two versions of a schematic or a board as pictures.

## Made because

It began in Tasmania in 1985 as an affordable board layout program for personal computers. It won the middle of the market by putting schematic, layout and outputs in one program at a price below the large vendors'.

## What it holds

- **Project** (`.PrjPcb`) with schematic sheets (`.SchDoc`), a board (`.PcbDoc`) and libraries.
- **Components** with parameters, footprints, and links to suppliers' part numbers, prices and stock.
- **Rules** for clearances, widths and more; violations from each check.
- **Variants** of an assembly: which parts are fitted.
- **Output jobs:** the set of fabrication and assembly files, generated together.
- **In the workspace:** releases with revisions and lifecycle states, and comments pinned to places on a sheet.

## The six things

As the family. In the workspace, a release is a frozen set of outputs with a revision and a state, and review comments are records.

## Same thing elsewhere

The bill of materials is also in the product data system and the planning system, and a spreadsheet goes to the assembler. Component choices depend on stock that changes daily, which is why the library links to distributors.

## Hollow use

Rule checks run with the rules loosened. Waived violations with no note.

## Without it

The records fit a plain record. Layout and rule checking are engines.

## Probes

None. Not installed here.
