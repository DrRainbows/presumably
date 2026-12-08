# 13. Operating and sustaining

## Status

Recalled on 2026-11-26 from the assistant's memory of the family. Three members written earlier (Epsilon3, OpenC3 COSMOS, Yamcs) sit in this family or beside it. The command path of this machine was checked the same day: none of the monitoring or cloud tools named here is installed.

## At a glance

- **Memory for:** what the thing is doing and has done since it left the factory. A spacecraft's telemetry and the commands sent to it. The measurements, logs and traces of running software. Alerts, incidents and who was called. Each asset with its condition and the work done on it. For an aircraft, every part fitted by serial number, every task done and due. Customers' requests and the answers. The manuals. Estimates of health. And which software version is on which unit in the field.
- **Its part of the loop:** the product keeps reporting. These are the longest loops in the registry: they run for decades.
- **Engine:** decoding of telemetry and checking against limits; storage and query of values over time; alert rules; paging and escalation; scheduling of maintenance by calendar, hours and cycles; choice of spares; detection of anomalies; publishing of manuals from modules; and staged roll-out of updates.
- **Who uses them:** operators and flight controllers, engineers on call, maintenance planners and technicians, airworthiness engineers, support agents, technical writers and logistics analysts.
- **Read this file when:** telemetry, an alert, an incident, a maintenance work order, an aircraft task card, a support ticket, a manual, a health score, or an update to units in the field is in play.

## Made because

A thing in use wears, drifts and breaks, and the people who use it are not the people who made it. Aviation built the strictest form, after accidents: every task signed by a licensed person, and every part with a limited life counted in hours and cycles. Plants got computerized maintenance systems in the 1980s. A spacecraft cannot be touched, so everything is telemetry and command. Software services run without pause and change daily, which brought monitoring and paging in the 2000s. Help desks have issued numbered tickets since the 1980s.

## What these tools hold

- **Mission operations:** the definition of every telemetry value (where it sits in the data, how to convert it, its limits) and of every command; the telemetry received; each limit crossed; each command sent, by whom, and whether the spacecraft confirmed it; procedures and their runs; contacts scheduled with ground stations; anomalies.
- **Running software:** metrics (numbers over time), logs (lines with a time), traces (the path of one request through many services); alert rules and their firings; incidents with a timeline, roles, a severity and updates; reviews afterwards with their follow-up actions; who was on call, who was paged and who acknowledged; objectives for reliability.
- **Assets and maintenance:** a register of assets in a tree; reports of problems; work orders with tasks, labour and parts; schedules of preventive work; meter readings; codes for the failure, its cause and the remedy.
- **Aircraft maintenance:** the aircraft as fitted, by position and serial number; the approved programme of tasks with intervals in hours, cycles and days; the forecast of what is due; work packages and task cards with signatures; defects whose repair has been put off, each with the rule that allows it and a deadline; orders from the authority and bulletins from the maker, with the status of each on each aircraft; the history of each life-limited part back to its manufacture.
- **Field service and support:** tickets with a requester, a state, an assignee, the conversation and clocks for reply and resolution; articles of knowledge; the installed base (which customer has which unit at which version under which contract); technicians' work orders.
- **Manuals and support data:** content in modules, each marked with the variants and serial numbers it applies to, reused by reference; and for each item of a product, the maintenance tasks it needs, how often, with what skills, tools and spares.
- **Health monitoring:** sensor data turned into health scores, warnings with their evidence, predictions of remaining life, and what was done about each warning.
- **Updates to fielded products:** each device with its present software version; each deployment with the result on every device.

**Ask the tool what it holds.** What it watches, and its record types and their states.

## The six things

| Thing | In this family |
|---|---|
| Kind (ask, promise, report) | Telemetry and logs are reports whose author is the thing itself. A command is an ask to a machine, and its confirmation a report. An alert is a report that a rule fired, and the rule is someone's standing ask. A ticket is a customer's ask. A task card is an ask that becomes a signed report. |
| Who, and with what authority | In aviation, the license number of the person who certifies. In mission operations, the operator, and a second person for a hazardous command. In paging, the person who acknowledged, with the time. |
| When | Everything has a time, and often two: when it happened at the thing and when it was received. |
| Basis | A task card names the revision of the manual used. An alert may link to its rule. Why a limit or an interval has the value it has is almost never held. |
| What it answers | A work order answers a fault report. An incident answers an alert. The link back to the design (the requirement that set the limit, the failure that the analysis foresaw) almost never exists. |
| Who may read | Operators. A customer sees only their own tickets. Aircraft records must be shown to the authority. |

## Exits

- **An alert or an incident:** fixed; found to be a false alarm, and the rule adjusted; accepted as a known issue; or the objective relaxed. Staying open: a muted alert, and an incident that recurs with the same follow-up actions undone.
- **A fault on an aircraft:** rectified; "no fault found", which says the report was wrong or the test was; deferred under the list of equipment an aircraft may fly without, which is an accepted difference with a deadline and a named rule; or accepted by the maker as a permitted repair or concession.
- **A support ticket:** solved; closed for want of a reply; answered "works as designed", which refuses the ask; merged; or handed to engineering.
- **A spacecraft anomaly:** resolved; a redundant unit switched in; or a workaround adopted for the rest of the mission.

## Speak to them

- **Mission control systems:** mostly particular to a mission. The database of telemetry and commands often follows a standard format.
- **Software monitoring:** a query language each, and REST interfaces. One open standard covers how software emits its measurements.
- **Maintenance systems:** web services and exports; phone applications for technicians.
- **Aviation:** standards for exchanging parts data, records and manuals between companies.
- **Help desks:** REST interfaces.

Things an agent gets wrong:

- **Acting.** Sending a command, acknowledging or resolving an alert, closing a ticket, signing a task: each is an act with authority. Read, unless told otherwise.
- **Reading silence as health.** No data may mean a dead sensor or a broken monitor. Ask when data last arrived.
- **Mixing the two clocks.**
- **Trusting an average** when the complaint is about the worst cases.
- **Forgetting that old data is coarser.** Most stores thin out or delete history.
- **Running up a bill.** Hosted monitoring charges by volume and by query.
- **Passing on logs and tickets.** They hold personal data and secrets.
- **Inferring that an aircraft is fit to fly.** That is a legal status certified by licensed people.

## Same thing elsewhere

An asset is the serial-numbered unit of family 8's as-built record and of family 6's configuration, and what is fitted now drifts from both. An incident lives in the paging tool, a chat channel, a ticket, a document and a public status page. A fault is a pilot's log entry, a work order, a removal record, a repair shop's finding and a line in a reliability report. A customer's problem is a support ticket and, if real, a defect in the engineers' tracker, joined by a number someone typed.

## Patterns frozen in

C14 (the product keeps reporting). D1 (write down how, and record each time), as the task card. E12 (a second pair of eyes), as the duplicate inspection. D7 (accepting a difference spends margin), as the deferred defect. E9 (deviance becomes normal), as the muted alert and the deferral renewed. D6 (ask why until the process changes), as the review after an incident. E10 (bad news travels slowly upward), answered by escalation on a timer. F6 (nested clocks): hours, cycles and calendar. A11 (tell the others what broke), as bulletins and status pages. E4 (the fix moves downstream): operations lives with what design left. G3 (a name that does not change), as the serial number.

The practice the family was made to carry: watch the thing; say in advance what counts as wrong; when it is wrong, tell a named person at once; fix it, or decide by authority to live with it for a stated time; write down what was done to which unit; learn from each failure and tell the others; and keep the manual true to the thing.

## Hollow use

Signs visible in the data:

- **Software.** Dashboards nobody opens. Alerts sent to a channel everyone has muted. Pages acknowledged and not acted on. The same incident every month. Reviews that conclude "human error". An objective set to whatever was achieved. A status page that stayed green through an outage.
- **Maintenance.** Preventive work orders closed in a batch at month end. Failure codes that are all "other". Work done with no work order. A backlog of years.
- **Aircraft.** Defects deferred again at the limit. "No fault found" three times on one unit. Task cards signed by someone who was not there.
- **Support.** Tickets closed to stop the clock and then reopened. "Solved" by a standard reply.
- **Manuals.** The manual says one thing and the technicians do another.
- **Health monitoring.** A model that warns so often nobody listens, or never warns.
- **Mission operations.** Limits set so wide they never trip. Values that have been "expected red" for years.

## Used for what it was not made for

Monitoring tools as business dashboards. Ticket systems as project trackers. Paging for things that are not urgent. A log store as the place where audit evidence is kept.

## Frameworks and standards

- **S1000D:** the international specification for technical publications in aerospace and defense. Content is held as data modules, each with a code that says which system it concerns and what kind of information it is, and each marked with what it applies to.
- **DITA:** the equivalent for commercial products and software: topics of fixed types, assembled by maps, reused by reference.
- **ATA iSpec 2200 and Spec 2000:** how aircraft manuals are numbered (chapter 32 is landing gear on every aircraft) and how airlines and suppliers exchange parts data and records.
- **The S-series support specifications:** a set from the European and American aerospace associations covering publications, materiel, support analysis, preventive maintenance, feedback of in-service data and training, with one data model beneath them.
- **CCSDS:** the space agencies' standards for telemetry, commands, time and orbit data, which let one agency's station serve another's spacecraft.

## Skip

Screens made for a wall. An agent needs what is wrong now and who holds it, what is due, what has been put off and until when, and one unit's make-up and history.

## Without it

The sensing, the storage of values over time and the real-time parts stay. The record of work (what was done to which unit, by whom, under which instruction) is a plain record, and aviation law already defines its content without naming a tool. What a plain record could add that these tools lack is the link back to why a limit or an interval is what it is.

## A member with no harness

Ask it, reading only:

1. What it watches or tracks, and its record types and their states.
2. What is wrong now: open alarms, incidents, faults and tickets; who holds each; how old each is.
3. What has been accepted or put off: silenced alerts, deferred defects, known issues; who decided, and until when.
4. For one unit: what it is made of now, and its history.
5. What is due.
6. When data last arrived.
