# Vector PREEvision

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 4, architecture and system models.
- **Memory for:** the whole electrical and electronic architecture of a vehicle in linked layers, from requirements down to the wires.
- **Engine:** consistency rules across the layers; metrics for comparing architectures (cost, weight, bus load); routing of wires through the vehicle's geometry; handling of all variants of a product line in one model.
- **Speak to it:** a desktop client on a shared database, with imports and exports in the car industry's formats. A scripting interface exists; details not known.
- **Unlike its family:** one industry's architecture frozen into a tool. Its layers are exactly the ones a car maker's electrical department is organized by.

## Made because

It came out of research in Karlsruhe with Daimler, through a spin-off company that Vector bought in 2010. A modern car has a hundred or more control units, several kinds of network and kilometres of wiring. Decisions about which function runs on which unit, on which bus, with which wire, interact through cost and weight, and no document set could hold them together.

## What it holds

- **Layers:** requirements; logical functions; software components in the AUTOSAR form; control units, sensors and actuators and the network between them; communication (signals, messages, services); the wiring harness (circuits, wires, connectors, and where they run in the vehicle).
- **Mappings** between layers: function to software component, software to control unit, signal to bus, connection to wire.
- **Variants:** one model holding every option of a vehicle line, from which a single vehicle's architecture is derived.
- **Formats in and out:** AUTOSAR XML, the network description files (DBC, LDF, FIBEX), the harness exchange formats (KBL, VEC), and ReqIF.

## The six things

As the family. The mappings are "what it answers" between layers, and they are complete by construction because the checks flag anything unmapped.

## Patterns frozen in

B4 (the organization and the thing have the same shape): each layer has a department. C17 (template and choices): the variant model. C8 (budgets for what is conserved): weight, cost and bus capacity.

## Hollow use

- Layers kept by different departments that drift, with the mappings between them repaired before each milestone.
- Metrics computed on placeholder costs and weights.

## Without it

The records fit a plain record, a large one. Wire routing and the metrics are computation. What stays is each department standing behind its layer.

## Probes

None. Not installed here.
