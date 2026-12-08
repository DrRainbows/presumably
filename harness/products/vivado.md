# Vivado

From AMD, which bought Xilinx in 2022.

## Status

Recalled on 2026-11-26; known thinly. Not checked against the product.

## At a glance

- **Family:** 5, detailed design and analysis (electronics; programmable logic).
- **Memory for:** the design of a programmable logic chip: source in a hardware description language, constraints on pins and timing, and the reports of each build.
- **Engine:** synthesis, placement and routing, which turn the description into a configuration for the chip, and timing analysis of the result.
- **Speak to it:** a Tcl command language. Every action in its windows is a Tcl command, and a whole build can be scripted and run with no screen.
- **Unlike its family:** it works only for its maker's chips. The report that matters is timing: whether every signal arrives in time, with the worst slack stated.

## The six things

A timing report is a report about the future with a margin in it. Negative slack is a mismatch the tool states exactly. Constraints files are the asks, and a wrong or missing constraint gives a clean report that means nothing.

## Hollow use

Timing "met" because the constraints were incomplete. Warnings by the thousand, unread.

## Probes

None. Not installed here.
