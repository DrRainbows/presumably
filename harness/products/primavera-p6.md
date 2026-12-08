# Primavera P6

From Oracle, which bought Primavera Systems in 2008.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. The table and field names below are leads.

## At a glance

- **Family:** 7, planning and tracking work (scheduling).
- **Memory for:** the schedule of a large capital project: tens of thousands of activities, the logic between them, resources, and every monthly update.
- **Engine:** the critical path calculation over all of it, resource levelling, and comparison of one version of a schedule with another.
- **Speak to it:** its export file, which is tab-separated text; an XML export; and web services on the enterprise edition.
- **Unlike its family:** contracts name it. An owner of a refinery, a rail line or a ship requires the contractor to submit the schedule in this tool's file format every month, and when a delay is disputed the files are evidence.

## Made because

Primavera, founded near Philadelphia in 1983, brought critical path scheduling to desktop computers for construction and engineering firms. It became the standard on projects where the schedule is a contract document, because the owner's and the contractor's planners could each open the same file and argue from it.

## What it holds

- **Projects** in an enterprise tree, each with a **work breakdown.**
- **Activity:** an id, a name, a type (a task, a milestone, a level-of-effort bar), original and remaining duration, percent complete, calendar, dates and float.
- **Relationships** of four kinds (finish-to-start, start-to-start and so on) with a lag.
- **Constraints** on dates. A mandatory one overrides the logic.
- **Resources and their assignments,** codes and user-defined fields.
- **Baselines:** saved copies of the project to measure against.
- **The data date.**
- **A scheduling log** written at each calculation, listing activities with no predecessor or successor, progress recorded out of sequence, and constraints.

In the export file (`.xer`): a header line, then tables introduced by `%T`, field names by `%F` and rows by `%R`. The main tables are `PROJECT`, `PROJWBS`, `TASK`, `TASKPRED`, `CALENDAR`, `RSRC` and `TASKRSRC`.

## The six things

It separates what was promised (the baseline), what is expected (the current dates) and what happened (the actuals). Who updated what is in the database's audit fields, not in the export. Basis for a percent complete is not held.

## Exits

A slip is recovered by changing logic or durations, or absorbed by re-baselining. The tool records neither as a decision. Comparing two months' files shows what changed, which is how a quiet re-baseline is found.

## Speak to it

Read the export file as text, table by table, or with an open library made for it. Check the data date first, then the scheduling options: one setting decides how out-of-sequence progress is treated, and it changes the dates.

## Same thing elsewhere

The owner's copy and the contractor's copy of the same schedule. A summary on slides. A cost system loaded from it.

## Patterns frozen in

B7 (a contract is a loop between strangers), with the schedule as a monthly deliverable. D3 (the slowest step sets the rate).

## Hollow use

As the family's schedule signs. Particular to contract schedules: logic and durations adjusted each month so that the completion date holds.

## Without it

The records are tables and the calculation is arithmetic. What stays is a file format that owner and contractor both accept.

## Probes

None. Not installed here.
