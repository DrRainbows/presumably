# ModelCenter

Ansys ModelCenter. Developed by Phoenix Integration, which Ansys bought in 2021.

## Status

Recalled on 2026-11-26; known thinly. Not checked against the product.

## At a glance

- **Family:** 5, detailed design and analysis (trade and optimization), and 18, integration.
- **Memory for:** a workflow that chains analysis tools: which program's output feeds which program's input, and the results of running the chain many times.
- **Engine:** it runs the chain, and wraps it in trade studies, optimization and design-of-experiments runs.
- **Speak to it:** wrappers around each tool, written as small scripts or file templates; a programming interface.
- **Unlike its family:** it connects to system models. A requirement or a value in a SysML model can be tied to an analysis workflow, so the model's numbers are computed and each requirement is checked against the result.

## Made because

A Virginia company built it in the 1990s for aerospace conceptual design, where a vehicle's sizing passes through a dozen programs owned by a dozen specialists, each handing files to the next by hand.

## The six things

It keeps what analysis usually loses: which tools, in which order, with which inputs, produced this number. With the link to a system model it also keeps which requirement the number answers.

## Patterns frozen in

A remedy for F11 (a person carries it between the tools), for analysis. G7 (computed, not stored), for the values in a system model.

## Hollow use

A workflow built for one study and never run again, because a tool in the chain was upgraded and its wrapper broke.

## Probes

None. Not installed here.
