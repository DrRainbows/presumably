# NPSS

The Numerical Propulsion System Simulation, managed by Southwest Research Institute for a consortium of engine makers and NASA.

## Status

Recalled on 2026-11-26; known thinly. Not checked against the product.

## At a glance

- **Family:** 5, detailed design and analysis (propulsion).
- **Memory for:** an engine as a network of components (inlet, compressor, burner, turbine, nozzle) joined by fluid and shaft connections, with each component's performance map.
- **Engine:** a solver that balances the whole cycle at a design point and across the operating range.
- **Speak to it:** its own object-oriented model language, in text files.
- **Unlike its family:** the common cycle analysis tool of the American jet engine industry and of NASA, also used for rocket engine cycles. An engine maker gives an airframe maker a model in it, so that the engine can be simulated without disclosing how it works.

## Patterns frozen in

B2 (agree at the cut): the engine model handed across a company boundary is the agreed description of what the engine will do.

## Probes

None. Not installed here.
