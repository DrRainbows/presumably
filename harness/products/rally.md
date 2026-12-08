# Rally

From Broadcom. For some years called CA Agile Central.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every address below is a lead.

## At a glance

- **Family:** 7, planning and tracking work (trackers).
- **Memory for:** the work of many agile teams in a large company: portfolio items, features, user stories, tasks, defects and tests, in iterations and releases.
- **Engine:** planning across teams with capacity and dependencies; and an interface that answers questions about the past.
- **Speak to it:** a web services interface, and a separate "lookback" interface that returns the state of any item at any earlier time.
- **Unlike its family:** a story has a state after "completed": **accepted.** The team says it is done; the product owner says it is accepted; and only accepted work counts toward the team's pace.

## Made because

Founded in Colorado in 2001 as one of the first tools for agile development, and taken up by banks, insurers and government contractors running dozens of teams to a shared plan.

## What it holds

- **Types:** portfolio items in a configurable hierarchy, user stories (which can nest), tasks, defects, test cases and results.
- **Display ids** by type: `US123`, `DE45`, `TA6`, `F7`.
- **Schedule state** of a story: defined, in progress, completed, accepted.
- **Iterations and releases** as time boxes.
- **Revision history,** and snapshots queryable by time.

## The six things

Acceptance by the asker, or the asker's stand-in, is a field. That is one of the things the registry says tools rarely keep.

## Speak to it

`https://rally1.rallydev.com/slm/webservice/v2.0/hierarchicalrequirement?query=(ScheduleState = "In-Progress")&fetch=FormattedID,Name,Owner,PlanEstimate`, with a key in a header.

## Hollow use

Stories accepted in bulk on the last afternoon of the iteration.

## Without it

All of it.

## Probes

None. Not exercised here.
