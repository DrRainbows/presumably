# Synopsys

The largest maker of chip design software. This file is about its design tools; its simulator is under [VCS](vcs.md).

## Status

Recalled on 2026-11-26; known thinly. Not checked against the product.

## At a glance

- **Family:** 5, detailed design and analysis (electronics; chips).
- **Memory for:** a digital chip's path from a description in a hardware language to a physical layout: the logic after synthesis, the placed and routed design, and the reports of timing, power and area at each step.
- **Engine:** logic synthesis, which it pioneered in 1986; placement and routing; and static timing analysis, whose report is the industry's reference for whether a chip will run at speed.
- **Speak to it:** Tcl scripts, and standard files for constraints and libraries.
- **Unlike its family:** its timing analysis is the sign-off that chip factories and customers accept. It also sells ready-made circuit blocks, and since 2025 it owns the simulation company Ansys.

## The six things

As [Vivado](vivado.md) on a larger scale: constraints are the asks, and the timing report is the report, accepted by all parties because of which tool produced it.

## Probes

None. Not installed here.
