# Questa

From Siemens (formerly Mentor Graphics). Its older sibling is ModelSim.

## Status

Recalled on 2026-11-26; known thinly. Not checked against the product. Command names below are leads.

## At a glance

- **Family:** 10, checking (chip verification).
- **Memory for:** as [Xcelium](xcelium.md): simulation runs, logs, waveforms and coverage, with a test plan that can be loaded beside the coverage.
- **Engine:** a logic simulator, with formal and structural checkers in the same family.
- **Speak to it:** command-line programs (`vlog` and `vcom` to compile, `vsim -c` to run without the screen, `vcover` to merge and report coverage) and script files.
- **Unlike its family:** the simulator most engineers and students have met, because a version of it is bundled with the design tools for programmable chips.

## Made because

As Xcelium. ModelSim dates from 1991; Questa extended it for the verification methods that large chips need.

## What it holds

As Xcelium. Messages in its transcript begin `# ** Error:` or `# ** Warning:`, which makes logs easy to search.

## Probes

None. Not installed here. Read the Xcelium file and the family file.
