# Microsoft Project

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Its server and online editions are being retired in favour of the paid plans in [Microsoft Planner](microsoft-planner.md).

## At a glance

- **Family:** 7, planning and tracking work (scheduling).
- **Memory for:** a schedule in a single file: tasks, the links between them, resources, up to eleven baselines, and progress.
- **Engine:** the critical path calculation, and the arithmetic that ties work, duration and people together.
- **Speak to it:** an XML export, which is plain to read; the binary file, through an open library; and the program's own macro language.
- **Unlike its family:** the most widely installed scheduling tool there is. In United States defense work the integrated master schedule of a program is very often a Project file, with add-on products around it for earned value and for checking.

## Made because

Microsoft released it in 1984. It put a bar chart and a critical path on every manager's desk, and for most organizations it defined what a schedule looks like.

## What it holds

- **Task:** a name, a duration, start and finish, predecessors written like `12FS+3d`, a constraint, percent complete, and an outline level in the breakdown.
- **Two numbers per task.** `ID` is the row and changes when rows move. `Unique ID` is permanent. Quote the second.
- **Manually scheduled tasks:** a mode in which a task's dates are whatever was typed and the logic is ignored.
- **Resources and assignments,** calendars, and a status date.
- **Baselines,** numbered 0 to 10.
- **Custom fields** with generic names (`Text1`, `Flag3`), whose meaning is local to each file.

In the XML export: `Project > Tasks > Task` with `UID`, `ID`, `Name`, `Start`, `Finish` and `PredecessorLink` elements.

## The six things

As the family for a schedule. The file has no record of who changed what. Baselines are overwritten without trace unless copies are kept.

## Things an agent gets wrong

Quoting the row number; trusting dates on manually scheduled tasks; comparing against the wrong one of eleven baselines; reading a linked master file whose links to its sub-files have broken.

## Hollow use

As the family's schedule signs, and one this tool invites: a schedule where most tasks are manually scheduled, which is a drawing of a schedule.

## Without it

The records are tables and the calculation is arithmetic.

## Probes

None. Not installed here.
