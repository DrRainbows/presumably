# CATIA

From Dassault Systèmes.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 5, detailed design and analysis (mechanical design).
- **Memory for:** the full three-dimensional definition of very large products: airframes, cars, ships.
- **Engine:** Dassault's own geometry kernel (CGM), with surface modelling strong enough for an aircraft's skin or a car body.
- **Speak to it:** its own files, a macro language, and neutral exports. The newer generation keeps its data on the [3DEXPERIENCE](3dexperience.md) platform and not in files.
- **Unlike its family:** the CAD of aircraft makers and many car makers. Two generations coexist: V5, which stores files (`.CATPart`, `.CATProduct`, `.CATDrawing`), and 3DEXPERIENCE, which stores data on a server. A supplier may be asked for either.

## Made because

A French aircraft maker wrote it in the late 1970s to design fighters in three dimensions, and spun off a company to sell it. An airliner designed entirely in it in the early 1990s, with no physical mock-up, set the pattern for the industry. Its hold comes from that: the customer's master definition is in it, so the supply chain's must be too.

## What it holds

A part as a tree of features in "bodies" and "geometrical sets"; an assembly as a product structure with positions and constraints; drawings; and tolerances and notes attached to the 3D model. Workbenches add composites, sheet metal, tubing, wiring harnesses and machining.

## The six things

As the family. The specification tree is a record of how the shape was made, which is a kind of basis for the geometry and not for the design decisions.

## Things an agent gets wrong

Assuming a V5 file and a 3DEXPERIENCE object are interchangeable. Opening a file made in a newer release with an older one, which fails.

## Hollow use

As the family's geometry signs. Particular here: a tree thousands of features long that only its author can edit, so everyone else works on a copy with the history removed.

## Without it

As the family.

## Probes

None. Not installed here.
