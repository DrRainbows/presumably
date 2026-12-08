# Appian

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 7, planning and tracking work (workflow).
- **Memory for:** processes an organization has drawn and automated, every running instance of each, and the tasks waiting on people.
- **Engine:** it executes process models: steps, branches, timers, escalations. It can also work out the process people really follow from system logs and compare it with the one that was drawn.
- **Speak to it:** each application exposes the web interfaces its builders chose. There is no general one.
- **Unlike its family:** a task sent to a group must be accepted by one person before it is worked. And its process mining sets the drawn process beside the lived one.

## Made because

Founded in Virginia in 1999 to automate business processes that span several systems and several people. It is heavily used in United States government, where it runs much of the paperwork of buying things, and in banks and insurers.

## What it holds

- **Process models,** drawn in a notation of nodes and lanes.
- **Process instances** with their history: each step, who did it, when.
- **Tasks:** assigned to people or groups, accepted by one, with a deadline and an escalation if it passes.
- **Records:** a unified view of data that may live in other systems.
- **Mined processes:** the paths actually taken, with their frequencies and durations.

## The six things

Acceptance of a task is recorded. A deadline with an escalation is a clock on the promise, kept by the tool. The comparison of drawn and mined processes is a "should be" beside an "is", for the way work is done.

## Patterns frozen in

D1 (write down how, and record each time), where the "how" executes. F3 (a promise has a name and a date), with the promise made by accepting.

## Hollow use

A drawn process that everyone bypasses by mail, which the mining will show if anyone runs it.

## Without it

A process is a record of steps and an instance is a record of what happened. What stays is the person who accepts a task.

## Probes

None. Not exercised here.
