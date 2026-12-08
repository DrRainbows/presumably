# Valispace

Since 2024 part of Altium, where it is being sold as a requirements and systems portal.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every address below is a lead.

## At a glance

- **Family:** 3, needs and requirements, and 4, architecture and system models (mission-level sizing).
- **Memory for:** the numbers of a design (each value with a unit, a formula and a margin, hung on a tree of components) and the requirements those numbers must meet.
- **Engine:** a calculation graph with units. Change one value and everything computed from it changes, up through the budgets, and each requirement tied to a value is re-judged.
- **Speak to it:** a web interface returning JSON, a Python package, and add-ins for spreadsheets and MATLAB.
- **Unlike its family:** the "is" is in the same tool as the ask and is computed. A requirement such as "mass below 5 kg" shows met or not met from the current value, with nobody typing a status.

## Made because

Founded in 2016 in Bremen and Lisbon by engineers who had sized small satellites with spreadsheets passed around by mail. A satellite's mass, power and data budgets are sums over every part, they change daily early in a design, and the spreadsheet holding them is always somebody's private copy. The product replaced that spreadsheet with a shared one that knows units and knows which requirement each number answers to.

## What it holds

- **Components** in a tree (the product breakdown).
- **Valis:** named values on a component, such as `Battery.mass`. Each has a unit, a formula that can refer to other valis, a margin, and minimum and maximum. Children roll up to parents.
- **Requirements** in specifications, with ids and parent links, and a **verification method** that can be a rule on a vali (for example `Satellite.mass < 5 kg`), which the tool evaluates.
- **Modes** of operation with a value per mode (power when transmitting, when idle), and simple timelines.
- History of every value; analyses and documents that quote live values.

**Ask the tool what it holds:** list the components of a project, then the valis of one component, through the interface.

## The six things

As the family for requirements, with a gain on "basis": a verification by rule points at the value and the formula it was judged from. For a value, who changed it and when is kept; why it changed is a comment at best.

## Engine

Unit-aware calculation with propagation, margins and roll-up. This is the rare engine in this family: it does on shared data what an engineer's spreadsheet does privately (pattern C8, budgets for what is conserved; pattern G7, computed and not stored).

## Speak to it

`https://<name>.valispace.com/rest/` with paths such as `valis/`, `components/`, `requirements/` and `project/` (recalled). The Python package is `valispace` on the public package index. The program can also run Python scripts inside itself.

## Same thing elsewhere

The same numbers live in the mass and power spreadsheets it replaced (often still kept), in the CAD model's mass properties, in analysis tools' inputs, and on budget slides. The add-ins exist to pull values into those places by reference.

## Hollow use

- Values typed in by hand with no formula, so nothing propagates.
- Margins set to zero to make a requirement show as met.
- Requirements with no rule, verified by a typed status as in any other tool.
- The spreadsheet still being the copy people trust.

## Without it

The records fit a plain record. The calculation with units has to be done by something, and a general tool can do it. What stays is agreement on which number is the current one.

## Probes

None. Not installed here.
