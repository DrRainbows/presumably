# 11. Quality

## Status

Recalled on 2026-11-26 from the assistant's memory of the family. Nothing here was checked against a product.

## At a glance

- **Memory for:** the mismatch itself. What was found wrong, on which thing, against which requirement; what was decided about it and by whom; why it happened; what was changed so it does not happen again; and whether that worked.
- **Its part of the loop:** the step after a report disagrees with an ask. Other families hold the ask or the report. This one holds the disagreement, its exit, and the learning. It also holds the process: procedures, training, calibration, and the audits that check they are followed.
- **Engine:** statistics on the process (is it stable, is it capable); calibration arithmetic; in the compliance tools, automatic tests of controls against the systems themselves. Otherwise workflow.
- **Who uses them:** quality engineers and inspectors, a review board for nonconforming material, auditors inside and outside, safety and environmental staff, and anyone who must sign a record.
- **Read this file when:** a nonconformance, a corrective action, a deviation, a complaint, an audit finding, a calibration record, a control chart or a compliance report is in play.

## Made because

Two forces. The first is the factory's own: a defect found late costs far more than one found early, and a defect whose cause is not removed comes back. The methods are a century old (control charts, 1920s) and were sharpened in Japan after 1950 and in the car industry after 1980.

The second is the outsider. A customer cannot inspect everything it buys, so it demands that the supplier run a system that would catch problems, and sends an auditor to see that the system exists. That is ISO 9001 and its descendants. Regulators of drugs, devices, food and aircraft demand the same with the force of law, and after 2002 the law on company accounts did so for financial controls. Most of what is bought in this family is bought to show such a reader that the system exists (pattern E11), which is why hollow use is so common here.

## What these tools hold

A quality system is a set of linked record types, much the same in every product:

- **Nonconformance** (also deviation, discrepancy, out-of-specification result): what was found, on which part, lot or serial number, against which drawing or procedure, how many, where, by whom.
- **Disposition** of nonconforming material, by a board with authority: rework, repair, use as is, scrap, return to supplier, regrade.
- **Corrective and preventive action** (CAPA): the source records, an investigation of root cause, actions with owners and due dates, extensions to those dates, and a check of effectiveness some time after closing.
- **Complaint** from a customer, with any report owed to a regulator.
- **Supplier corrective action request,** sent to a supplier, with their answer.
- **Audit:** a plan, a checklist, and **findings** graded major, minor, observation or opportunity for improvement.
- **Controlled document** and **training record:** which procedure is in force, and who has been trained on which version.
- **Calibration record:** each measuring instrument, its interval and due date, its readings as found and as left, and the standards it was checked against.
- **Inspection record:** each characteristic measured, with its limits; a first-article report for the first unit of a design.
- **Change control, risk assessments, management review.**

In safety and environmental systems the same skeleton appears as incident, near miss, investigation, action, inspection and permit. In compliance systems it appears as risk, control, test of the control, issue, exception and attestation.

**Ask the tool what it holds.** Find its record types, the states of each, and how one links to another: a nonconformance to its corrective action, that to a change, that to training.

## The six things

| Thing | In this family |
|---|---|
| Kind (ask, promise, report) | Marked by record type, more clearly than in most families. A nonconformance is a report of a mismatch. A disposition is a decision. A corrective action is an ask with an owner and a date. An attestation is a signed "is". |
| Who, and with what authority | Strong where the law reads the record: signatures that state their meaning, and a board whose members are named. Elsewhere, a login. |
| When | Every step is dated, and ages are watched: days open, days overdue, number of extensions. |
| Basis | Attached evidence, and the root cause analysis. The second is the weak point: "operator error" is the commonest cause on record. |
| What it answers | A nonconformance points at the part, lot, order and requirement. A corrective action points at the records that prompted it. |
| Who may read | By site and department. Suppliers see only their own requests. Health records are walled off. |

Regulators of drug making have their own list of what a trustworthy record needs, known as ALCOA: attributable, legible, contemporaneous, original, accurate. The first and third are "who" and "when". The others concern whether the record itself can be believed.

## Exits

This family is where exits are decided, and its dispositions map onto them directly:

| Disposition | Exit |
|---|---|
| rework to the drawing | the thing is fixed |
| scrap and make another | the thing is fixed, by replacement |
| use as is; repair to an agreed state short of the drawing | the difference is accepted, by people entitled to accept it, often including the customer |
| regrade for another use; change the drawing | the ask is changed |
| no defect found; measurement error | the report was wrong |
| return to supplier | handed over, with a request for their corrective action |

Staying open has names too: interim containment, an extended due date, "monitoring", a concession for a limited quantity.

## Speak to them

- A web interface on most, with records exported as spreadsheets and PDFs for auditors.
- Statistics tools read tables of measurements and have their own scripting.
- The car industry exchanges measured characteristics in one text format (see [Q-DAS](../products/q-das.md)).
- Compliance tools read other systems through those systems' own interfaces.

Things an agent gets wrong:

- Reading "closed" as "solved". Closed means the workflow ended. Look for the effectiveness check and for recurrence.
- Counting nonconformances as a measure of quality. A falling count may mean fewer problems or less reporting.
- Reading a control chart's limits as the specification limits. Control limits come from the process's own behaviour.
- Taking a calibration sticker's date as proof. The record of readings is the proof.

## Same thing elsewhere

One defect commonly exists as: a failed step in a test result; a tag on the part; a nonconformance here; a hold on stock in the planning system; a line in the supplier's own system; a corrective action; a change order in the product data system; a row in the weekly quality slide; and a number in a customer scorecard.

What crosses: lot, serial and order numbers typed across; exports to spreadsheets; in the Salesforce-based members, shared records with service and sales.

## Patterns frozen in

E1 to E4 (the loop, four exits, the standing mismatch, the fix moves downstream), D6 (ask why until the process changes), D4 (stop the line), D5 (watch the process, not only the part), D7 (accepting a difference spends margin), D1 (write down how, and record each time), E12 (a second pair of eyes: the audit), A7 (a rule from outside), E11 (the record serves the reader with power), C10 (rigor in proportion to consequence), A11 (tell the others what broke).

The practice the family was made to carry: when something is found wrong, write it down where it was found; contain it; let people with authority decide what happens to the thing; find out why, past the first answer; change the process, not only the part; check later that the change worked; tell everyone who could meet the same problem; and have someone from outside look, now and then, at whether all of this is really done.

## Hollow use

Signs visible in the data:

- Root cause "human error", action "retrained", again and again.
- Corrective actions closed before any time has passed in which recurrence could be seen, or an effectiveness check that reads "no recurrence in 30 days" for something that happens twice a year.
- The same feature dispositioned "use as is" lot after lot, and the drawing never changed (pattern E9).
- Due dates extended three and four times.
- A burst of closures in the weeks before an audit.
- Very few nonconformances from an area everyone knows has problems.
- Audit findings closed by revising a procedure that the floor does not follow.
- Training completed by reading and signing, a whole department on one afternoon.
- Control charts with no out-of-control points marked, or drawn after the shift from numbers written down earlier.
- Calibration records whose as-found and as-left readings are always identical and always nominal.
- Compliance evidence that is a screenshot, and policies nobody has opened since they were generated from a template.

## Used for what it was not made for

The corrective action system as the company's general to-do list. Audit checklist tools for any repeated task at all. Statistics packages for business figures. Compliance platforms as project trackers.

## Frameworks and standards

- **ISO 9001:** the general standard for a quality management system. Its descendants add a trade's own demands: **AS9100** (aerospace: configuration control, first articles, special processes, counterfeit parts), **AS9110** (aircraft maintenance), **AS13100** (aero engines), **IATF 16949** (cars, with the "core tools" below), **ISO 13485** (medical devices).
- **The car industry's core tools:** advance planning of product quality, approval of production parts before shipment, failure mode and effects analysis, measurement system analysis, statistical process control.
- **21 CFR 820** (the United States rule for device makers, aligned with ISO 13485 from 2026) and **Part 11** (electronic records and signatures).
- **Methods of investigation:** the eight disciplines (8D), five whys, the fishbone diagram.
- **The older teachings** the methods come from: Shewhart's control charts, Deming's cycle of plan, do, check, act, the Toyota practice of stopping the line, Six Sigma's define, measure, analyse, improve, control.
- **CMMI:** five levels of process maturity, used to assess suppliers of software and systems.
- **ISO 14001** (environment) and **ISO 45001** (health and safety): the same management-system form applied to those subjects.
- **HACCP** (food): identify the points where a hazard can be controlled, set a limit at each, monitor it, and record what was done when the limit was passed.
- **For financial and security controls:** the Sarbanes-Oxley Act's demand that management test and certify its controls; SOC 2 reports and ISO 27001 certificates, which customers ask of software suppliers.
- **The Baldrige criteria:** a national award's framework for judging a whole organization.

## Skip

Dashboards of counts. For most work an agent needs one record with its links, its history and its signatures, and the list of open records by age.

## Without it

The records fit a plain record. The statistics are computation.

What would still be needed: people with authority to accept a difference, who stand behind each disposition, and often the customer's agreement; someone from outside who looks; instruments whose calibration can be traced; signed records a regulator accepts; and the practice of asking why, which no tool supplies.

## A member with no harness

Ask it, reading only:

1. Which record types exist, with which states?
2. One nonconformance: what was found, on what, against which requirement, the disposition, and who decided.
3. One corrective action: its sources, the stated root cause, the actions, the due dates and any extensions, and the effectiveness check.
4. Open records by age and stage.
5. Which steps carry signatures, and what each signature means.
6. How records link to each other and to parts, lots and suppliers.
