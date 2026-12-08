# SolidWorks

From Dassault Systèmes.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 5, detailed design and analysis (mechanical design).
- **Memory for:** parts, assemblies and drawings, as the family.
- **Engine:** the Parasolid kernel, licensed from a rival; add-ons for stress and flow analysis and tool paths.
- **Speak to it:** its own files (`.sldprt`, `.sldasm`, `.slddrw`), a COM programming interface with a macro recorder, and neutral exports.
- **Unlike its family:** the commonest mechanical CAD in small and mid-sized companies, and what most mechanical engineers learned on. Its files open only in the same or a newer yearly release.

## Made because

Founded in Massachusetts in 1993 to bring parametric solid modelling to ordinary Windows computers at a fraction of the incumbents' price. Dassault bought it in 1997 and has kept it apart from CATIA.

## What it holds

- **A feature tree** per part; **configurations** (variants of a part or assembly inside one file); **custom properties** such as part number and material, which feed the drawing's title block and the bill of materials.
- **Assemblies** that refer to part files by path, which is why moving files breaks them and why a vault is needed ([SolidWorks PDM](solidworks-pdm.md)).
- **Design tables** in an embedded spreadsheet.

## Things an agent gets wrong

Reading a part's properties without saying which configuration. Each configuration can have its own.

## Hollow use

As the family's geometry signs, and: a configuration per customer order, hundreds in one file.

## Without it

As the family.

## Probes

None. Not installed here.
