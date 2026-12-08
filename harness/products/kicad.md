# KiCad

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product: it is not installed on this machine. Every command below is a lead.

## At a glance

- **Family:** 5, detailed design and analysis (electronics). Open source.
- **Memory for:** a board design as text files: schematic, layout, symbols and footprints.
- **Engine:** electrical and design rule checks, routing, a circuit simulator, a 3D view.
- **Speak to it:** the files themselves, and a command-line program that runs checks and exports outputs with no screen.
- **Unlike its family:** free, and its files are readable text, so a board can be kept in Git, compared between commits, and checked automatically on every change. An agent can read a schematic directly.

## Made because

Started in 1992 by a French university researcher. From about 2013 a European physics laboratory funded professional development so that open hardware would have an open tool. It is now good enough that companies use it for products.

## What it holds

- **Project file** (`.kicad_pro`), **schematic** (`.kicad_sch`), **board** (`.kicad_pcb`), in a nested-parenthesis text form.
- **Symbols with fields** (value, footprint, a manufacturer's part number) and **nets.**
- **Design rules** and the violations found.

## Speak to it

`kicad-cli sch erc <file>` and `kicad-cli pcb drc <file>` run the checks. `kicad-cli sch export netlist` and `kicad-cli pcb export gerbers` write outputs. The exit code can be made to fail on violations, so the check can gate a change.

## Patterns frozen in

D9 (let a machine make the check that recurs) and E12 (a second pair of eyes), available to electronics because the files are text.

## Without it

The files are a plain record already. The checks are computation.

## Probes

None. Not installed here. It installs without an account; the first probe would be `kicad-cli version`.
