# LS-DYNA

Owned by Ansys since 2019.

## Status

Recalled on 2026-11-26; known thinly. Not checked against the product.

## At a glance

- **Family:** 5, detailed design and analysis (structures).
- **Memory for:** a model of a fast, violent event in a keyword text file, and the state of the model at many instants.
- **Engine:** explicit time-stepping: crash, impact, blast, forming of sheet metal, drop tests.
- **Speak to it:** the keyword file, which is text with lines beginning `*`; and result files read by its post-processor or open readers.
- **Unlike its family:** the standard for vehicle crash simulation. Regulators' crash test dummies and barriers exist as validated models for it, shared across the car industry.

## Made because

It descends from a code written at a United States weapons laboratory in the 1970s to simulate impacts. Car makers adopted it when crash tests became too costly to run for every design change.

## The six things

None in the file. The shared dummy and barrier models are a rare case of validated inputs maintained in common: basis that a whole industry agreed on.

## Things an agent gets wrong

Trusting a run whose total energy did not stay balanced, or whose mass was artificially increased to shorten the run. Both are reported in its output files and should be checked first.

## Probes

None. Not installed here.
