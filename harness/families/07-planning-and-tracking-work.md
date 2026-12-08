# 7. Planning and tracking work

## Status

Recalled on 2026-11-26 from the assistant's memory of the family. Nothing here was checked against a product.

## At a glance

- **Memory for:** promises about the future, and reports against them. Who will do what by when, in what order, at what cost; and how far along each piece is said to be.
- **Its part of the loop:** the promise, the assignment, and the report of progress. In a service desk, also the ask itself, since the asker is outside the team.
- **Engine:** arithmetic on plans. Dates worked out from durations and from what must come before what; the longest chain through the work; value earned against money spent; forecasts from past pace. Elsewhere, a workflow with states.
- **Who uses them:** planners and schedulers, project managers, cost analysts, every team that has a board, and anyone who files a request.
- **Read this file when:** a schedule, a board, a ticket, a backlog, a status report or an earned value figure is in play.

## Made because

Work that takes many people a long time needs agreement on who does what and when (pattern F3). Two calculation methods of the late 1950s, for a chemical plant and a missile program, made that agreement computable. A customer paying over years also wants to know whether it is getting what it pays for, so the United States government has required contractors on large contracts to plan in budgeted pieces and report value earned against cost since 1967. Software teams' bug lists of the 1990s became general trackers for any work. Help desks became trackers for requests from customers and employees. And the form under all of them (a list of items, each with an owner, a state and a date) is sold bare as "low-code" for anyone to shape.

## What these tools hold

Four kinds of member, one skeleton:

- **A schedule:** activities with an id, a duration, start and finish dates and a calendar; links saying which must precede which; constraints that pin a date; a breakdown of the work into a tree; resources; and for each activity three versions of each date: the **baseline** (what was promised), the **forecast** (what is now expected) and the **actual** (what happened). Also the **data date**: the day as of which progress was last recorded.
- **Earned value records:** control accounts, each with one manager who answers for it; work packages with a budget spread over time; a stated method for claiming progress; actual costs from the accounts; and a written explanation whenever a variance passes a threshold.
- **A tracker:** items with an id, a type, a reporter, an assignee, a status, a priority, an estimate, a parent, links and a history; boards whose columns are the states; time boxes; a backlog.
- **A service desk:** a request with a requester who is outside the team, a clock for when it must be answered and resolved, a group and a person assigned, a state, a code for how it was resolved, and often two kinds of comment: those the requester sees and those only staff see.
- **A workflow or low-code tool:** tables, forms and steps that the customer defines.

**Ask the tool what it holds.** Its item types, its states, what each state means here, and the as-of date of whatever you are reading.

## The six things

| Thing | In this family |
|---|---|
| Kind (ask, promise, report) | Mixed in one record. An item is someone's ask, someone's assignment, and the current claim of progress all at once. A schedule is clearer than most: baseline, forecast and actual are separate fields. |
| Who, and with what authority | The assignee was assigned. Whether they agreed is almost never recorded. The exceptions are worth knowing: a control account manager signs for scope, budget and schedule; a few trackers have an "accept" or "work on it" step; some workflow tools make a person claim a task from a queue. Who may change the baseline is a matter of permission and, in earned value, of a formal request. |
| When | Created and updated times, due dates, and the data date. |
| Basis | Rarely any for a status. "Ninety percent complete" is a typed number. Earned value forces a basis by fixing the method in advance: some packages earn nothing until finished. An estimate may have a written "basis of estimate" in a proposal. |
| What it answers | A parent item or a branch of the work breakdown. For a ticket, the requester. A link to a requirement is rare. |
| Who may read | By project or space. Service desks split what the requester may see from what staff see. |

## Exits

- **A tracker's resolutions:** done, won't do, duplicate, cannot reproduce. See [Jira](../products/jira.md).
- **A late schedule:** recover (the thing is fixed); re-baseline (the promise is changed, with or without anyone's agreement); or carry the slip.
- **In earned value,** there is a formal way to admit that a plan can no longer be met: an over-target baseline, set with the customer's approval. It is the recorded exit for a goal nobody believes (pattern E7).
- **A service desk:** resolved by the worker, then closed when the requester confirms or stays silent for some days. Several record how often a ticket was reopened.
- **Staying open:** carried to the next time box, sent to the backlog, blocked, on hold. Service desks type the reason for a hold (awaiting the caller, a supplier, a change), and some boards require a written reason when an item is blocked.

## Speak to them

- **Schedules** travel as export files: a tab-separated text format from Primavera, an XML format from Microsoft Project, and a binary Project file that an open library reads.
- **Earned value** data goes to the United States government as a standard set of JSON files.
- **Trackers and service desks** have web interfaces. Many return few fields unless asked for more.

Things an agent gets wrong:

- Reading percent complete as a fact.
- Comparing dates from two schedule files with different data dates, or counting calendar days where the schedule counts working days.
- Taking a status name to mean what it means elsewhere. "Done", "resolved" and "closed" are local words.
- Treating estimate points as hours.
- Reading "closed" on a ticket as "the requester's problem is solved".
- Trusting a critical path that runs through activities whose dates are pinned by constraints.

## Same thing elsewhere

One piece of work is commonly a line in the schedule, an item in the tracker, a work package in the cost system, a charge number on time sheets, a row in a resource spreadsheet, an action in a meeting's minutes and a line on a status slide. The schedule and the tracker usually disagree about its date, and nobody reconciles the two with the time sheets.

## Patterns frozen in

F3 (a promise has a name and a date), B5 (one who answers), C5 (freeze it, then change it on purpose: the baseline), C6 (which definition, as of when: the data date), C7 (a gate before each step you cannot undo: milestones and stage gates), C8 (budgets for what is conserved: money, time, people), D2 (limit what is in work), D3 (the slowest step sets the rate: the critical path), C12 (risk is a report about the future), E5 (the goal slides), E7 (the goal nobody believes), E8 (the measure becomes the goal), E10 (bad news travels slowly upward), F5 (one picture everyone can see: the board, the bar chart), F6 (nested clocks: the day, the sprint, the quarter, the milestone).

The practice the family was made to carry: break the work down until each piece has one owner who agrees to it; link the pieces by what must come first; freeze the plan; report against it at a regular beat, honestly, with a stated as-of date; when the plan can no longer be met, say so, and change it on purpose with those who are owed; limit what is in work; and look ahead at what will slip.

## Hollow use

Signs visible in the data:

- **Schedules.** Activities with no predecessor or no successor. Dates pinned by constraints so that nothing can move. Progress that equals time elapsed. An activity at ninety percent for months. A baseline replaced every month so that the plan always matches what happened. A separate real plan on a whiteboard or in a spreadsheet.
- **Earned value.** Indices at 1.00 for a year and then a cliff. A large share of the budget in "level of effort", which always earns exactly its plan. Variance explanations that repeat word for word.
- **Trackers.** Items moved to done in a batch on the last day. The same items carried over every time box. Estimates that grow so the pace looks steady. Status changes with no work linked. Items blocked for months. A backlog of thousands that will never be done. A board looked at only in the meeting about the board.
- **Service desks.** Tickets resolved to stop the clock and reopened the next day. "Awaiting customer" used to pause it. Tickets closed by a timer with no word from the requester. Changes labelled routine to skip approval.
- **Low-code.** Hundreds of small applications whose builders have left.

United States defense auditors publish a fourteen-point check for schedules (missing logic, pinned dates, long lags, high float and the like), which is a public checklist for hollow use, and one product in this family exists to run it.

## Used for what it was not made for

A tracker as a requirements tool, a risk register, a test log, a customer list and a hiring pipeline. A scheduling tool as a cost system. A service desk for projects and for personnel cases. Low-code applications as the record of a critical process. And the spreadsheet as all of them.

## Frameworks and standards

- **PMBOK:** the Project Management Institute's body of knowledge, behind the most common project manager's certificate.
- **PRINCE2:** the British government's method. Its mark is management by exception: each level is given tolerances on time, cost and scope, and reports upward only when a tolerance will be exceeded.
- **Scrum:** short time boxes, an ordered backlog, one person who decides the order, a daily meeting, a review and a look back. **Kanban:** make the work visible, limit how much is in progress, and measure how long things take. **SAFe:** a scheme for many agile teams, with a planning event every quarter; common in large companies and in defense.
- **Critical chain:** take the padding out of each task and pool it as one shared buffer, then manage by how fast the buffer is being used.
- **Last Planner,** from lean construction: the people who will do the work make the week's promises themselves. Each week the share of promises kept is counted, and the reason for each one missed is written down. It is the plainest working form of the loop in this registry.
- **Stage-gate:** phases separated by gates, each with a decision of go, kill, hold or recycle.
- **NASA's NPR 7120.5:** the life cycle of a NASA program, with named phases, reviews and decision points, and a required statement of how likely the cost and schedule are to be met.
- **The Adaptive Acquisition Framework:** the United States Department of Defense's six paths for buying things, chosen to fit what is being bought.
- **Shape Up:** fixed six-week cycles with a stated "appetite" (how much the thing is worth, in time) in place of an estimate, and no backlog.
- **EIA-748:** the 32 guidelines for an earned value management system. With it, the government's work breakdown standard (MIL-STD-881) and its guides for assessing schedules and estimates.
- **ITIL:** the practices of an IT service desk: incident, problem, change, request.

## Skip

Dashboards, burndown charts, colour schemes, most automation. An agent needs the items, their states and history, the baseline and the as-of date.

## Without it

The memory fits a plain record, and the calculations are arithmetic.

What would still be needed: a person who says "I will", which no tool can do for them; someone with authority to change the plan; a baseline that customer and contractor both accept; money that must balance; and people's time and attention, which are conserved.

## A member with no harness

Ask it, reading only:

1. What is an item here, and what are its states?
2. As of what date is this current?
3. Is there a baseline, and who may change it?
4. Who is assigned, and is there any record that they agreed?
5. What is late, blocked or oldest?
6. How is a status set, and on what basis?
7. What does each item serve: a parent, a requester, a requirement?
