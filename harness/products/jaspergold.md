# JasperGold

From Cadence.

## Status

Recalled on 2026-11-26; known thinly. Not checked against the product.

## At a glance

- **Family:** 10, checking (chip verification; proof).
- **Memory for:** properties a chip design must satisfy, and for each, whether it was proven for all possible inputs.
- **Engine:** formal proof on the design itself. Where a property fails it produces a waveform showing how.
- **Speak to it:** a command shell in the Tcl language.
- **Unlike its family:** proof where the simulators sample. Among its uses: proving that no path leads from a secret to an observable pin, and proving that the wiring between blocks matches a table in a spreadsheet.

## Made because

Formal proof entered chip design after a processor's arithmetic fault in 1994. A small company made it usable by ordinary verification engineers, as a set of ready-made applications for common questions, and Cadence bought it in 2014.

## What it holds

A result per property: proven; a counterexample; proven only to a stated depth; and for conditions the engineers hoped to see, covered or unreachable. "Unreachable" is itself useful: it proves that a gap in simulation coverage can never be hit and may be excluded.

## The six things

As the proof tools generally: a result is a proof on a stated basis, here the constraints placed on the inputs. Over-constrain the inputs and everything proves.

## Probes

None. Not installed here. Read the family file.
