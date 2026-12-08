# 12. Risk, safety, reliability

## Status

Recalled on 2026-11-26 from the assistant's memory of the family. The program folders and the command path of this machine were checked the same day and no member is installed here.

## At a glance

- **Memory for:** what could go wrong and what is being done about it. Risks with their likelihood, consequence, owner and plan. Hazards with their causes, effects, controls and the check on each control. The ways each part can fail and what follows. The argument that a system is safe enough, with its evidence. For an information system, the controls required, how each is met, the weaknesses found and the plan for each. For spacecraft, predicted close approaches. And in every case, who accepted what remains.
- **Its part of the loop:** reports about the future, and the fourth exit. This is the family whose central act is a named person accepting a difference.
- **Engine:** simulation of schedules and costs by random trials; fault tree arithmetic; prediction of failure rates; fitting of curves to failure data; propagation of orbits; and scanners that check configurations.
- **Who uses them:** risk managers, safety engineers, reliability engineers, security assessors and the officials who authorize systems, and flight safety analysts.
- **Read this file when:** a risk register, a hazard log, a failure modes analysis, a fault tree, a safety case, a security plan with its list of weaknesses, or a collision warning is in play.

## Made because

Each method here came out of an accident or the fear of one. Analysis of failure modes was a military procedure by 1949. Fault trees were invented in 1961 and 1962 for a missile's launch control. Probabilistic assessment of a whole plant came from the nuclear industry in 1975. The structured study of process hazards came from the chemical industry in the 1960s, and the duty to argue a safety case from an offshore fire in 1988. Two shuttle accidents showed how a risk matrix can be filled in while a known problem becomes ordinary. Security authorization of government systems became law in the United States in 2002. Collision warnings became routine after two satellites collided in 2009.

## What these tools hold

- **A risk:** a statement (if this, then that), scores for likelihood and consequence, an owner, a handling choice (accept, reduce, transfer, watch), steps with dates, and a history. Many keep two ratings: as it stands now, and as it will stand after the steps.
- **A hazard:** its causes and effects, a severity and a probability, controls in a fixed order of preference (design it out, add a safety device, warn, write a procedure), how each control is verified, the risk that remains, and who accepted it.
- **A failure mode:** the item and its function, how it fails, the effect locally and on the whole, the cause, the present controls, ratings, a recommended action with an owner and a date, and the ratings afterwards.
- **A fault tree:** a top event, the logic beneath it, and for each basic event a probability and its source. The results are the combinations that cause the top event and its probability.
- **Reliability data:** predictions for each part, block diagrams, records of failures and of running time without failure, and fitted distributions.
- **A safety case:** claims, the arguments for them, the evidence, and the assumptions, as a graph.
- **A security package:** the system's boundary and category; each control with a statement of how it is met and the assessor's result; a list of weaknesses with milestones; the evidence; and the official's decision, with a date and an expiry.
- **A conjunction warning:** two objects, the time of closest approach, the miss distance, the probability of collision, and how uncertain each orbit is.

**Ask the tool what it holds.** Its record types, and the definitions of its scales: what a likelihood of 4 means in this installation.

## The six things

| Thing | In this family |
|---|---|
| Kind (ask, promise, report) | A risk is a report about the future. A step to reduce it is a promise. A control becomes an ask on the design. The rating promised after the steps is a promise; the present rating is a report. |
| Who, and with what authority | Stronger here than anywhere. The level of the risk sets the rank of the person who may accept it, and the acceptance is signed. |
| When | Assessed on, review due, and for an authorization, an expiry. |
| Basis | The weak point. A probability may be a measurement, a handbook figure or a guess on a scale of one to five, and the record rarely says which. |
| What it answers | A control answers a hazard; a requirement and a test should answer the control. The links to those usually cross into other tools as typed numbers. |
| Who may read | Security findings are restricted. Safety findings are often restricted by lawyers. |

## Exits

All four are named. The hazard is designed out. The risk is reassessed on new data and found smaller or larger. The requirement is changed, or a waiver granted. Or what remains is accepted by the person with the authority for that level. Staying open has names too: "watch" and "monitor", and a weakness whose milestones are moved each quarter.

## Speak to them

Most are desktop programs with their own files or a database, and they export tables. The security tools exchange machine-readable files: scan results, checklists, and a newer standard format for whole security plans. The space services have web interfaces.

Things an agent gets wrong:

- **Multiplying scores.** Likelihood 3 times consequence 4 is not 12 of anything. The scales are ranks.
- **Reading "closed" as "no risk".** A closed hazard has verified controls and an accepted remainder.
- **Reading "mitigated" as done.** Look at the steps and their dates.
- **Taking a probability at its word.** Ask where it came from.
- **Reading an authorization as "secure".** It is the acceptance of a stated risk for a period, usually with conditions.
- **Passing on findings.** Details of weaknesses are restricted.
- **Reading a low collision probability from poor tracking as safety.**

## Same thing elsewhere

A hazard's control is a requirement in family 3 and a test in family 10. A risk's steps are tasks in the schedule of family 7. A failure mode appears in the analysis, the fault tree, the test plan and the maintenance plan. A weakness in a security package is also a ticket in a tracker.

## The risk register kept in a spreadsheet or a tracker

The commonest tool of this family is not a product of it. A register in [Excel](../products/excel.md) has a row for each risk and columns for the statement, the scores, the owner, the steps and the status. It loses the history of each rating, the link to the tasks that reduce the risk, and the signature of whoever accepted it. A register in a tracker such as [Jira](../products/jira.md) gets the history and the owner without effort, and loses the matrix. Either works when the practice is present.

## Patterns frozen in

C12 (risk is a report about the future). D7 (accepting a difference spends margin). C10 (rigor in proportion to consequence), as the graded assurance levels of every safety standard. B5 (one who answers), as the acceptance authority. E12 (a second pair of eyes), as independent assessment. E9 (deviance becomes normal) and E10 (bad news travels slowly upward), as what the family exists to prevent. C13 (decide once, write why). G10 (a form is a theory): each worksheet's columns are a method.

The practice the family was made to carry: imagine failure before it happens, by a method that forces completeness; rate it honestly; act on the worst first; verify each control; have the right person accept by name what remains; and look again whenever anything changes.

## Hollow use

Signs visible in the data:

- **Risk registers.** The same top five for years. Everything rated medium. Likelihood that falls with time and no recorded action. Risks closed in the week before a review. Steps with no dates. No risk that ever became a problem, because nothing links the register to what actually went wrong.
- **Failure modes analysis.** Done after the design was frozen. Copied from the last product. Every detection rating the same. No recommended actions. Never updated from failures in service.
- **Hazard logs.** "Procedure" or "training" as the control for everything. Verification "by analysis" with no reference. Closure with no signature at the right level.
- **Fault trees.** Probabilities with no source. A tree that arrives at exactly the required number.
- **Security packages.** Statements copied from the wording of the control. Milestones moved each quarter. Scans of part of the system. An authorization renewed on an unchanged package.
- **Safety cases.** Written after the decision. Evidence nobody opened.

## Used for what it was not made for

A risk entered to win budget. A risk entered as cover. A failure modes analysis produced as a deliverable for the customer and not as an aid to design. Counts of scan findings as a measure of a team.

## Frameworks and standards

- **MIL-STD-882:** system safety in United States defense. Four severities and five probabilities give four levels of risk, each with a named rank that may accept it.
- **ARP4754 and ARP4761:** development and safety assessment of civil aircraft, with five assurance levels.
- **ISO 26262** (cars), **IEC 61508** (the general standard for safety functions), **IEC 62304** (software in medical devices) and **ISO 14971** (risk management for medical devices): each grades the rigor demanded by the harm possible.
- **STPA:** a hazard analysis that models the system as controllers, the actions they command and the feedback they receive, and asks how each action could be unsafe: not given, given wrongly, given too early or late, stopped too soon or kept too long. Its model is the loop of this theory.
- **NIST SP 800-53** (a catalogue of security controls) and **800-171** (the 110 requirements for contractors holding government information); **CMMC** (the defense department's certification against the second); **ISO/IEC 27001** (a certified management system for information security); **ISO/SAE 21434** (security of road vehicles).
- **MITRE ATT&CK:** a catalogue of what attackers have been seen to do. **CVSS:** a score from 0 to 10 for the severity of a weakness.
- **FAA Part 450:** licensing of launch and reentry, with limits on the risk to the public stated as numbers.

## Skip

Coloured matrices. An agent needs each open item with its rating, owner, controls or steps and their state, and who accepted what.

## Without it

The record is plain: an item with an owner, a state, links and a history, and that is why spreadsheets and trackers serve. What stays: the engines, the methods that force completeness, and the named person's acceptance.

## A member with no harness

Ask it, reading only:

1. Its record types and the definitions of its scales.
2. For one item: the statement, the history of its rating, the owner, the controls or steps and their state, the evidence, and who accepted it, when, at what level.
3. Items past their review date.
4. Items closed in the last period, and how.
5. For any number: where it came from.
