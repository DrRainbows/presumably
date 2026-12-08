# Systems Tool Kit (STK)

From Ansys, which bought its maker, AGI, in 2020. It was first called Satellite Tool Kit.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every command below is a lead.

## At a glance

- **Family:** 4, architecture and system models (mission level). Much of its use is analysis, family 5.
- **Memory for:** a scenario: a span of time, and objects in it (satellites, aircraft, ground stations, ships, sensors, radios) with their motion and their properties.
- **Engine:** physics. It propagates orbits and trajectories and computes when one object can see or reach another, subject to constraints such as line of sight, elevation angle, range and lighting.
- **Speak to it:** a text command language, and an object interface usable from Python, MATLAB, .NET and Java. It can run without its windows.
- **Unlike its family:** its answers are reports about the future, computed from laws of motion. The value of an answer depends on the inputs: which orbit data, how old, which propagator.

## Made because

Founded in 1989 near Philadelphia by engineers from General Electric's space division, AGI sold to mission planners the calculations each space program had been writing for itself: where will the satellite be, when can a ground station see it, what can its sensor cover. A free basic version spread it through the industry and paid modules followed. It became the common tool of United States space and defense mission analysis.

## What it holds

- **Scenario:** an analysis period and an epoch.
- **Objects** in a tree: Satellite, Aircraft, Ship, GroundVehicle, Missile, Facility, Place, Target, AreaTarget, each able to carry Sensor, Transmitter, Receiver and Antenna children. Also Constellation, Chain (a sequence of links that must all hold), CoverageDefinition and FigureOfMerit.
- **Propagators** for each moving object: simple two-body, with the main gravity terms, from published two-line element sets (SGP4), or high precision.
- **Access:** the list of time intervals in which one object can reach another.
- **Data providers:** named tables of results (positions, angles, ranges, access times) from which reports and graphs are drawn.
- **Files:** a scenario file and one file per object, or a single packaged file.

## The six things

Not a record of statements. Its outputs are reports and deserve the same questions: on what basis (which element set and how old, which propagator, which constraints), as of when, and who ran it. None of that travels with a picture or a number copied out of it.

## Speak to it

- **Connect commands,** sent as text: create an object, set its orbit, compute access, ask for a report.
- **The object interface:** in Python, start or attach to the application, take the root object, make a scenario, add children, call `GetAccessToObject` on one object with another, compute, and read a data provider over a time span. A newer Python package from Ansys wraps the same model.
- **Without windows:** its engine can be started with graphics off, for batch runs.

Things an agent gets wrong: reporting an access time without saying the scenario's time span and the age of the orbit data; forgetting that a default constraint, or none, was in force.

## Same thing elsewhere

The same mission numbers appear in link and power budget spreadsheets, in the system model's values, and in proposal slides as pictures from its three-dimensional view.

## Hollow use

- The animated picture shown at a review with nobody able to say what was assumed.
- Coverage computed with no constraints set, so everything can see everything.
- Orbit data months old used to plan next week.

## Without it

The physics must be computed by something and must be right. The laws are public, and so are open libraries for them. What stays is someone standing behind the inputs.

## Probes

None. Not installed here.
