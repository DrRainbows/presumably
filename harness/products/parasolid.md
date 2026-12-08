# Parasolid

Owned by Siemens.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 5, detailed design and analysis (geometry kernels).
- **Memory for:** nothing an agent meets directly, except its file format. It is the engine inside other programs.
- **Engine:** exact solid modelling: joining, cutting, blending and offsetting shapes whose faces are mathematical surfaces.
- **Speak to it:** through the programs built on it. Its transmit file (`.x_t` as text, `.x_b` as binary) passes exact geometry between them.
- **Unlike its family:** the most widely used kernel. It is inside NX, Solid Edge, SolidWorks, Onshape and many analysis and machining programs, including ones sold by its owner's rivals.

## Made because

It came out of a Cambridge, England, research group in the 1980s. Writing a robust kernel takes decades, so nearly every CAD maker licenses one. Programs that share this one exchange geometry without loss.

## Things an agent gets wrong

Expecting a `.x_t` file to carry feature history, dimensions or tolerances. It carries the final shape only.

## Without it

A kernel is the clearest case of an engine that cannot be reasoned away. An assistant calls one.

## Probes

None. Not installed here.
