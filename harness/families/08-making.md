# 8. Making

## Status

Recalled on 2026-11-26 from the assistant's memory of the family. The record types of one member, ERPNext, were read from its source earlier in this project. Docker, kubectl and CMake are installed on this machine and have probes. Nothing else here was checked.

## At a glance

- **Memory for:** what was actually made, and with what. The orders to buy, make and ship; every movement of material; who did which step on which unit, when; the programs the machines ran; what the machines themselves reported; and, for software, what was built from what and put where.
- **Its part of the loop:** the doing, and the first report that it was done. The resource planning systems here are also the ledgers for what is conserved: material, money and machine hours.
- **Engine:** planning arithmetic (what must be bought and made, by when, to meet demand); costing; enforcement of the order of operations; tool path calculation and its simulation; real-time control of machines; and for software, building and deploying.
- **Who uses them:** planners, buyers, machinists, operators, technicians, production and manufacturing engineers, controls engineers, and software developers.
- **Read this file when:** a work order, a purchase or sales order, a stock figure, a traveler, a machine program, a control system tag or a build pipeline is in play.

## Made because

A factory that keeps separate books for sales, purchasing, stock and accounts spends its time reconciling them. Material planning was computed from bills of materials in the 1960s, widened to capacity and money in the 1980s, and became one database for the whole firm in the 1990s. Between that database and the machines sit the systems that tell an operator what to do next and record that it was done, which the drug and aerospace trades need as proof. Under those are the controllers that have run machines since the late 1960s. Software grew its own factory: a build that runs on every change, and a record of what is deployed.

## What these tools hold

- **Resource planning:** items, bills of materials and routings; sales orders (a customer's ask), purchase orders (an ask to a supplier) and work orders (an ask to the shop); stock by location, lot and status; every goods movement; costs; and planning's messages that supply and demand have come apart.
- **Shop floor systems:** each work order's operations and their status; labour and machine time; the instructions shown; data and sign-offs collected at each step; the genealogy of which lot of material went into which unit; holds.
- **Machining:** tool paths tied to a part's geometry, the programs generated for a particular machine, and the simulation that proves a program before it runs.
- **Plant control:** tags, each a named point with a value. A control loop's tag has its set point (should be) and its process value (is) side by side. Alarms with a priority and a state. Control logic. A history of every tag for years. Batch records.
- **The software factory:** pipeline definitions; each run with its steps and logs; the things built; and deployments, which say what version is running where since when.

**Ask the tool what it holds.** Its document types and their statuses. For one order, the chain of documents before and after it.

## The six things

| Thing | In this family |
|---|---|
| Kind (ask, promise, report) | Clear for orders, by document type. Resource planning also keeps the promise apart from the ask: a requested date and a confirmed date are different fields, on sales orders and on purchase orders. A goods movement is a report, and its type code says which kind. |
| Who, and with what authority | A user on every transaction. Authority is often a number: who may release a purchase of what value. Shop floor systems can check, before a step, that the operator is certified and the tool in calibration. |
| When | Often three dates on one transaction: when it happened, the date on the document, and when it was keyed. |
| Basis | A reference to the document it follows. Paying a supplier requires three to agree: the order, the receipt and the invoice. |
| What it answers | The document chain, and "pegging": which customer order a work order or a purchase exists to serve. |
| Who may read | Roles by plant, company and function. Controlled materials are flagged. |

## Exits

- **Stock that does not match the book:** an inventory adjustment with a reason code. The record is corrected to match the world.
- **An order that will not be met as written:** rescheduled, short-closed (less is accepted than was ordered), or cancelled. A back order is staying open.
- **An invoice that does not match:** paid if within a configured tolerance, blocked if not. The tolerance is an accepted difference set in advance by someone with authority.
- **Nonconforming product:** the dispositions of family 11.
- **A failed build or deployment:** fixed, reverted, or passed by overriding the gate.
- **In operations of software services,** an "error budget": a stated amount of failure that is accepted. When it is spent, changes stop until reliability is restored. It is an accepted difference with a size and a consequence.

## Speak to them

- **Resource planning:** a web interface on each (often OData), reports, and for the oldest, screens named by transaction code.
- **Shop floor systems:** an interface each; most exchange with planning in a standard form.
- **Plant control:** an industry standard for reading tags and their structure (OPC UA), and one for machine tools (MTConnect). Reading is safe. Writing to a tag moves a machine.
- **The software factory:** command lines and web interfaces.

Things an agent gets wrong:

- Taking the book stock for what is on the shelf.
- Reading a due date without asking whether it is the requested date or the confirmed one.
- Treating a status of "released" or "complete" as meaning what it means in another system.
- Writing to anything in a control system. Ask first, always.
- Reading a green pipeline as "tested and deployed". Ask what ran and what is running.

## Same thing elsewhere

One part is a material here, an item in the product data system, a model in CAD, and a line in a supplier's system under the supplier's own number. One step of work is an operation here, an instruction in a document, a program on a machine, and a stamp on a traveler. The bill of materials that engineering released and the one manufacturing builds from are kept in step by an interface or by people.

## Patterns frozen in

C8 (budgets for what is conserved), as the ledger. D1 (write down how, and record each time), as routing, instruction and traveler. D3 (the slowest step sets the rate). D4 (stop the line). D2 (limit what is in work). E1 (the loop), literally, in every control loop. C7 (a gate before each step you cannot undo). F8 (line of sight to the want), as pegging. D9 (let a machine make the check that recurs), as the build pipeline. C14 (the product keeps reporting).

The practice the family was made to carry: make only what is asked for; record every movement of anything conserved, when it happens; do each step as written and sign for it; stop when something is wrong; keep the book and the floor in agreement by counting; and promise dates that the plan can actually meet.

## Hollow use

Signs visible in the data:

- **Planning.** Book stock that nobody trusts, and a spreadsheet of shortages that everyone does. Planning messages ignored by the thousand. Lead times and standard hours unchanged for a decade. Orders whose due dates are all in the past. A supplier's "confirmed" date that equals the requested date on every line.
- **Shop floor.** Every step of a traveler signed in the last minute of the shift. Instructions never opened. Measurements all nominal. A paper traveler kept beside the electronic one.
- **Plant control.** Alarms acknowledged by the hundred with no action. Control loops switched to manual and left there. Interlocks bypassed.
- **Software.** A main branch that is red and ignored. Tests rerun until they pass. Gates overridden as routine. Switches for unfinished features that are never removed.

## Used for what it was not made for

Resource planning systems as document stores and as approval tools for everything. Shop floor systems as time clocks. Build servers as general schedulers. Container platforms for things that needed one computer.

## Frameworks and standards

- **The Toyota Production System:** make only what the next step asks for, stop on a defect, write the standard way of doing each job, and improve it. **Theory of constraints:** the slowest resource sets the rate of the whole. **Total productive maintenance:** the operators look after the machines.
- **Six Sigma.**
- **Trade rules for making:** AS9100 and AS9145 (aerospace), IATF 16949 (cars), good manufacturing practice (drugs and devices: if it is not written down, it did not happen), Nadcap (an industry-run audit of special processes such as heat treatment and welding), IPC-A-610 (what an acceptable solder joint looks like).
- **For plants:** ISA-95 (the levels from machine to business system, and how they exchange), ISA-88 (batch recipes), the alarm management standard, the controller programming languages (IEC 61131-3), OPC UA, MTConnect.
- **For software:** continuous delivery (every change kept releasable by an automated pipeline) and site reliability engineering (objectives for a service's reliability, and the error budget).

## Skip

Dashboards and the many screens for configuration. An agent needs orders with their chains, stock with its status, the as-built record, and what is deployed.

## Without it

Less than in the record-keeping families. What is conserved has to be counted, and every movement recorded from somewhere to somewhere: that ledger stays, whatever holds it. Machines must be controlled in real time by something beside them. Software must be built and run.

What a plain record could hold: the orders and their chains, the instructions, the as-built record. What would still be needed beyond the ledger and the machines: a count of the real stock, a person signing each step, and the record a customer or regulator accepts.

## A member with no harness

Ask it, reading only:

1. Its document types and their statuses.
2. For one order: what it answers and what answers it; requested, confirmed and actual dates; quantities ordered, confirmed, delivered and scrapped.
3. Stock of one item by location and status, and when it was last counted.
4. Open exceptions: planning messages, holds, blocked invoices.
5. In a control system: the tags, the alarms and their states, the loops in manual, the bypasses in force.
6. In a pipeline: the last runs, and what is deployed where.
