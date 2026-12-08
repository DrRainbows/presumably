# LabVIEW

From NI (National Instruments), part of Emerson.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 10, checking (hardware test), and 5, detailed design and analysis.
- **Memory for:** how a test rig or laboratory set-up measures and controls: programs drawn as diagrams of wired blocks, with a panel of controls and indicators for each.
- **Engine:** a graphical programming language with drivers for nearly every instrument and data acquisition card, and versions that run on real-time controllers and programmable logic chips.
- **Speak to it:** hardly at all from outside. Its programs are binary files. A command-line program can run one or build one.
- **Unlike its family:** the common language of laboratory and test automation since 1986, written mostly by engineers who are not programmers. Its files cannot be compared as text.

## Made because

NI wanted to sell instruments that plugged into a computer, and scientists would not write C to use them. A program that looks like a wiring diagram of instruments could be written by anyone who could wire a bench. Decades of test rigs were built that way.

## What it holds

- **A VI** (virtual instrument): one program, with a front panel and a block diagram. VIs call other VIs.
- **A project** grouping VIs, hardware targets and build specifications.
- **Measurement data,** by habit in NI's TDMS files, which carry named properties at the level of the file, the group and the channel.

## The six things

None held. What a rig measures, with which scaling and which limits, is inside the diagrams, and why is in the head of whoever drew them.

## Same thing elsewhere

The test procedure document says what should be measured. The VI is what is measured. They are kept by different people and drift.

## Patterns frozen in

F11 (a person carries it between the tools), in its usual form here: one engineer who understands the rig's program.

## Hollow use

- One very large diagram that nobody will touch.
- No version control, because the files do not merge and differences can be seen only with a special tool.
- Scaling factors and limits typed as constants in the diagram.

## Without it

Instrument control is computation and can be written in any language; the drivers are the hard part. What stays is the measurement.

## Probes

None. Not installed here.
