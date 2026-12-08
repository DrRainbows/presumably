# NASA CEA

Chemical Equilibrium with Applications, from NASA Glenn Research Center.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 5, detailed design and analysis (propulsion).
- **Memory for:** nothing between runs. Given propellants, a mixture ratio and a chamber pressure, it returns the composition and properties of the hot gas and the ideal performance of a rocket engine.
- **Engine:** chemical equilibrium by minimizing free energy, with a large database of species.
- **Speak to it:** a short text input file and a text output file. A web form and wrappers in Python exist.
- **Unlike its family:** the starting point of nearly every rocket engine design since the 1960s. Its numbers (chamber temperature, characteristic velocity, specific impulse at a given expansion) are the ideal that a real engine is then measured against.

## Made because

NASA's propulsion laboratory wrote it so that every engine designer would compute combustion the same way from the same thermodynamic data.

## The six things

None. Its output is a report about an ideal: equilibrium or frozen flow, no losses. Quoting a specific impulse from it without saying which assumption, which pressure ratio and which mixture ratio is the commonest way to mislead with it.

## Things an agent gets wrong

Presenting its ideal performance as what an engine will deliver. Real engines fall short by an efficiency that must come from test.

## Without it

Equilibrium chemistry is computation, and open libraries do it. What stays is test data for the real engine.

## Probes

None. Not installed here.
