# MATLAB System Composer

From MathWorks.

## Status

Checked in part on 2026-11-26 against System Composer 2.1 in MATLAB R2021b, which is installed on this machine. The lines marked (seen here) come from building a two-component architecture in memory that day, without saving it. The rest is recalled, and newer releases have added to the interface.

## At a glance

- **Family:** 4, architecture and system models.
- **Memory for:** an architecture of components, ports and connections, as the top layers of a Simulink model.
- **Engine:** analysis functions written in MATLAB that walk the architecture and roll up properties such as mass, power or cost; and simulation, once components are given behaviour.
- **Speak to it:** MATLAB commands, in the program or from the command line.
- **Unlike its family:** the architecture and the detailed design are the same model. A component's behaviour is a Simulink model, a state chart or a physical model, and the whole thing runs. It is not SysML.

## Made because

MathWorks released it in 2019. Control and signal-processing engineers in car and aerospace firms already designed in Simulink, and their architecture lived in a separate SysML tool or in slides, joined by hand. Putting the architecture above the design in the same tool removed that joint for the buyers who were already paying for MATLAB.

## What it holds

- **Components, ports, connectors** in a model file (`.slx`), with **interfaces** defined in a data dictionary (`.sldd`).
- **Profiles and stereotypes** (an XML file) that add properties with units to components, ports and connectors.
- **Views:** a filtered picture of the architecture, defined by a query (for example every component with a given stereotype).
- **Allocation sets:** which element of one architecture is allocated to which element of another, such as functions to hardware.
- **Requirement links** to its sister toolbox for requirements, and from there to tests.
- **Sequence diagrams** that can be checked against a simulation.

## Speak to it

In MATLAB (seen here unless marked):

- `systemcomposer.loadModel('<name>')` opens a model and `systemcomposer.createModel('<name>')` makes one in memory. Both functions exist; `createModel` returned an object of class `systemcomposer.arch.Model`.
- `m.Architecture` has `Components`, `Ports` and `Connectors`. `addComponent(a, 'Pump')` and `addPort(c.Architecture, 'out', 'out')` worked, and `{a.Components.Name}` listed the names.
- `connect(c1, c2)` made no connector when the two components' ports had different names. It joins ports that share a name.
- `find(m, systemcomposer.query.Property('Name') == 'Pump')` returned the one matching element.
- An analysis is a function called for every element of an instantiated architecture (`instantiate`, then `iterate`) (recalled).
- Run without the screen with `matlab -batch "<commands>"`. On this machine each such run took about twenty seconds and printed a harmless error on exit.

Things an agent gets wrong: trying to open the model without a licence for this toolbox; writing into the `.slx` file, which is a zip of XML that the tool expects to be exactly as it left it.

## Same thing elsewhere

The same architecture is often also drawn in a SysML tool for the customer, because the contract asks for SysML.

## Hollow use

As the family, and: stereotype properties left at their default of zero, so every roll-up reads zero or reads wrong without anyone noticing.

## Without it

The records fit a plain record. Simulation of the behaviours is the engine and has to be computed by something.

## Probes

None of its own. A probe that starts MATLAB is in the [MATLAB](matlab.md) file; the commands above were run by hand on the date given.
